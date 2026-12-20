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

## How Claude adds content

When you finish a chapter, Claude adds the notes, characters, connections and encyclopedia entries to `updates.json` in this repository. The next time you open the site signed in, it saves them into your Supabase automatically and shows "Added … from Claude" at the bottom. Each update is applied only once, so later edits you make yourself are never overwritten.

## Deep dives

The **Deep dives** tab holds literary analysis by chapter, by book and by series: the heart of each chapter, connections, patterns and motifs, lore, character turns, foreshadowing (hidden until your story point reaches the payoff), what other readers and scholars noticed, and content angles. Pick a pattern to see every point about it in story order. When you finish a chapter, Claude adds that chapter's dive and updates the book and series dives.

**Timeline** has four views: Events, Mood (tension and mood per chapter, drawn as ridgelines), Voices (who narrates each chapter, drawn as a braid) and Relationships (two threads that draw together or apart). **Deep dives** also holds Key lines, a Pattern map and Recaps (one-minute and short versions, switchable) with video-title ideas. Rules of magic live inside the encyclopedia entries, with an all-rules view under "Rules of magic".

`claude-content/` holds the scripts Claude uses to generate the encyclopedia and the dives, so a future session can pick up where this one left off.

## Backups

**Backup & restore > Download full backup** saves everything, fan art included, in one file.

A GitHub Action also backs everything up to `backups/` every Sunday, for free. See `backups/README.md`.
