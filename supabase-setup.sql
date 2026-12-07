-- Elderlings Ledger: Supabase setup
-- 1. Replace loombakritagya05@gmail.com (it appears 7 times) with the email you
--    created your Supabase login with. Tip: use Find & Replace.
-- 2. Paste this whole file into Supabase: SQL Editor > New query > Run.
-- Running it again later is safe.

-- Where your characters, connections and chapter notes are kept
create table if not exists public.docs (
  col        text        not null,   -- 'chars', 'links' or 'chapters'
  id         text        not null,
  data       jsonb       not null,
  updated_at timestamptz not null default now(),
  primary key (col, id)
);

alter table public.docs enable row level security;

drop policy if exists "Anyone can read" on public.docs;
drop policy if exists "Owner can add"   on public.docs;
drop policy if exists "Owner can edit"  on public.docs;
drop policy if exists "Owner can delete" on public.docs;

-- Everyone can view your tracker
create policy "Anyone can read" on public.docs
  for select using (true);

-- Only you (signed in) can change it
create policy "Owner can add" on public.docs
  for insert to authenticated
  with check (lower(auth.jwt() ->> 'email') = lower('loombakritagya05@gmail.com'));

create policy "Owner can edit" on public.docs
  for update to authenticated
  using      (lower(auth.jwt() ->> 'email') = lower('loombakritagya05@gmail.com'))
  with check (lower(auth.jwt() ->> 'email') = lower('loombakritagya05@gmail.com'));

create policy "Owner can delete" on public.docs
  for delete to authenticated
  using (lower(auth.jwt() ->> 'email') = lower('loombakritagya05@gmail.com'));

-- Where your fan art is kept (publicly viewable pictures)
insert into storage.buckets (id, name, public)
values ('art', 'art', true)
on conflict (id) do update set public = true;

drop policy if exists "Anyone can view art"  on storage.objects;
drop policy if exists "Owner can upload art" on storage.objects;
drop policy if exists "Owner can change art" on storage.objects;
drop policy if exists "Owner can delete art" on storage.objects;

create policy "Anyone can view art" on storage.objects
  for select using (bucket_id = 'art');

create policy "Owner can upload art" on storage.objects
  for insert to authenticated
  with check (bucket_id = 'art' and lower(auth.jwt() ->> 'email') = lower('loombakritagya05@gmail.com'));

create policy "Owner can change art" on storage.objects
  for update to authenticated
  using (bucket_id = 'art' and lower(auth.jwt() ->> 'email') = lower('loombakritagya05@gmail.com'));

create policy "Owner can delete art" on storage.objects
  for delete to authenticated
  using (bucket_id = 'art' and lower(auth.jwt() ->> 'email') = lower('loombakritagya05@gmail.com'));
