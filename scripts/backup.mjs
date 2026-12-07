// Weekly backup: copies every note, character, connection, encyclopedia entry
// and piece of fan art from Supabase into this repository (backups/ folder).
// Uses only the public read access in config.js, so no secrets are needed.
import { readFile, writeFile, mkdir, access } from 'node:fs/promises';

const cfg = await readFile(new URL('../config.js', import.meta.url), 'utf8');
const url = (cfg.match(/supabaseUrl:\s*"([^"]+)"/) || [])[1]?.replace(/\/+$/, '');
const key = (cfg.match(/supabaseKey:\s*"([^"]+)"/) || [])[1];
if (!url || !key) throw new Error('config.js is missing supabaseUrl or supabaseKey');

const out = { app: 'elderlings-ledger', v: 3, exported: new Date().toISOString(), chars: {}, links: {}, chapters: {}, codex: {}, meta: {} };
for (let offset = 0; ; offset += 1000) {
  const res = await fetch(`${url}/rest/v1/docs?select=col,id,data&order=col.asc,id.asc&limit=1000&offset=${offset}`, { headers: { apikey: key } });
  if (!res.ok) throw new Error(`Reading notes failed: ${res.status} ${await res.text()}`);
  const rows = await res.json();
  for (const r of rows) if (out[r.col]) out[r.col][r.id] = r.data;
  if (rows.length < 1000) break;
}

const paths = new Set();
for (const col of ['chars', 'codex']) for (const o of Object.values(out[col])) {
  if (o?.img?.path) paths.add(o.img.path);
  for (const a of o?.art || []) if (a?.img?.path) paths.add(a.img.path);
}
await mkdir(new URL('../backups/art/', import.meta.url), { recursive: true });
let added = 0, failed = 0;
for (const p of paths) {
  if (!/^[\w.-]+$/.test(p)) continue;
  const file = new URL(`../backups/art/${p}`, import.meta.url);
  try { await access(file); continue; } catch {}
  const res = await fetch(`${url}/storage/v1/object/public/art/${p}`);
  if (!res.ok) { failed++; continue; }
  await writeFile(file, Buffer.from(await res.arrayBuffer()));
  added++;
}
await writeFile(new URL('../backups/data.json', import.meta.url), JSON.stringify(out, null, 1));
const n = c => Object.keys(out[c]).length;
console.log(`Backed up ${n('chars')} characters, ${n('chapters')} chapters, ${n('links')} connections, ${n('codex')} encyclopedia entries; ${paths.size} pictures (${added} new${failed ? `, ${failed} failed` : ''}).`);
