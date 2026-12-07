# Backups

Every Sunday a GitHub Action copies everything from Supabase into this folder:

- `data.json`: every character, connection, chapter note and encyclopedia entry.
- `art/`: every piece of fan art, kept under the same file names Supabase uses.

Every weekly copy stays in this repository's history, so you can go back to any week.

## Restoring

1. If your pictures were lost: in Supabase, open **Storage → art** and upload every file from `backups/art/`.
2. On the site, sign in, open **Backup & restore**, choose `backups/data.json` (download it from GitHub first), and click **Replace everything** twice.

You can also run a backup immediately: **Actions → Weekly backup → Run workflow**.
