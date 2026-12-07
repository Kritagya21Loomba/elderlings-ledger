# Elderlings Ledger

A Realm of the Elderlings reading companion: a character tree (groups or family view), chapter notes, and a character directory with fan art.

Anyone can view the site. Only you can edit, after signing in.

## How it fits together

| Part | What it does |
| --- | --- |
| `index.html` | The whole site |
| `config.js` | Your Supabase Project URL and public key |
| `supabase-setup.sql` | Creates the storage for notes and pictures, and the "only I can edit" rules |
| GitHub Pages | Hosts the site for free |
| Supabase | Saves your notes and fan art, and handles your login |

## Setup

1. **Supabase:** in SQL Editor, paste `supabase-setup.sql` (with your email filled in) and click **Run**.
2. **config.js:** fill in `supabaseUrl` and `supabaseKey` (the anon or publishable key, never the secret key).
3. **GitHub Pages:** in the repository, go to **Settings > Pages**, choose **Deploy from a branch**, select **main** and **/ (root)**, and save. The site appears at `https://<your-username>.github.io/<repository-name>/` within a minute or two.
4. **Sign in** using the link at the bottom of the site, then **Backup & restore > Restore from a backup file** to bring in your tracker.

## Backups

**Backup & restore > Download full backup** saves everything, fan art included, in one file. It's worth doing every so often.
