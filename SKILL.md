---
name: h07-hotel-xiaohongshu-content-pack
description: Hotel and guesthouse Xiaohongshu (RED) post pack generator. Given a property name and details, it drafts a compliant note (title, body, tags, banned-word check) plus a cover image made from real photos or AI images, and files everything under Desktop/Xiaohongshu/<property>/<Mmonth Dday>/. It never publishes automatically. Use when asked for a Xiaohongshu hotel note, a hotel post pack, or a guesthouse note.
---

# H07 Hotel Xiaohongshu Content Pack

> **Language versions:** this folder contains `SKILL.md` (English) and `SKILL.zh-CN.md` (Chinese) side by side. Install **one** language version, not both.
>
> Windows font support and the `--root` option were added on 2026-12-02. See `THIRD_PARTY_NOTICES.md` before publishing.

## Risk red line (read first)

**This skill generates content and saves files. It never publishes.** It was verified on 2026-07-12 that calling any `xiaohongshu-mcp` `publish_content` interface, including scheduled publishing, triggered an account risk warning on Xiaohongshu. Publishing must be done by the user in the Xiaohongshu app: create a note, paste the title/body/tags, upload the cover, and tap Publish.

Compliance rules applied to every draft:

- No absolute claims: "best", "No. 1", "top", "absolutely", "lowest price on the web".
- No engagement bait: "like and follow", giveaways, "share to win".
- No price promises, no off-platform contact details (WeChat, phone in DMs).
- No invented data. Room types, scores and reviews need a source.
- Externally sourced images (for example Wikimedia) keep author credit and `is_original=false`.

## What it does

Input: property name + property details (location, room types, selling points, price, real guest reviews).

Output:

1. A compliant note: title (<= 20 characters), body (<= 1000 characters, 400-600 preferred), 6 precise tags, banned-word self-check.
2. A cover image: 2x2 collage of real photos or AI-generated images, 1080x1440, with overlaid title text.
3. A filed content pack: `Desktop/Xiaohongshu/<property>/<Mmonth Dday>/` (default root is `~/Desktop/小红书`; use `--root` for an English folder name), one subfolder per property, date subfolders so repeat notes never overwrite earlier ones.

## Workflow

### Step 1: Parse the input

Extract the property name (required; used as the folder name) and property details. If details are missing or vague, first look up public information (Ctrip/Qunar ratings, facilities, guest reviews). If core information (location, room types, key selling points) still cannot be found, ask the user. Never invent missing data.

### Step 2: Draft the note

- Title <= 20 characters, using contrast / numbers / pain-point formulas. Example: "Dujiangyan guesthouse blind box: I stayed three nights".
- Body <= 1000 characters, 400-600 preferred. Structure: hook (a pitfall or counter-intuitive observation) -> location and transport -> room experience -> pros and cons -> who it suits.
- Put SEO long-tail keywords in the first three lines, e.g. "Dujiangyan guesthouse recommendation / Chengdu weekend getaway".
- End with a comment prompt, not a request for likes.
- Six precise tags, including SEO keywords.
- Run the banned-word self-check: absolute claims, engagement bait, price promises, off-platform solicitation, invented data.

### Step 3: Make the cover (real-photo collage or AI collage; both use `make_cover.py`)

Real photos, preferred:

```bash
python3 scripts/make_cover.py \
  --folder ~/Desktop/hotel-photos \
  --out /tmp/xhs_work/cover.png \
  --title "Hotel name" --sub "Branch name" --desc "One-line hook" --style gold
```

The script takes the first four images in the folder, builds a 1080x1440 2x2 collage, adds a centre dark overlay and bold outlined text (`gold` or `white`).

AI images, when no real photos exist: call `ImageGen` for 3-4 realistic 1024x1024 base images (prompt: "real photograph, no text, no watermark"), then collage them with `make_cover.py --images a.png b.png c.png d.png`.

Wikimedia real-photo fallback: `python3 scripts/cover_real.py "<search term>" <output dir> "<title>"`. It writes `credits.txt`; keep the attribution. Network access may be unavailable; fall back to AI images.

Chinese fonts: the scripts look for Windows `msyh.ttc` / `simhei.ttf` first, then macOS and Linux fonts. Add your own font path if none of them exist.

### Step 4: File the pack

```bash
python3 scripts/save_pack.py \
  --hotel "Property name" \
  --note /tmp/xhs_work/note.md \
  --images /tmp/xhs_work/cover.png \
  --date 2026-07-13
```

`--date` creates a `7月13号/` subfolder. Omit it to save directly into the property folder. Existing files are never overwritten. `--root` changes the output root, e.g. `--root ~/Desktop/Xiaohongshu`.

### Step 5: Hand off

Tell the user where the files are and that publishing is manual: open the Xiaohongshu app, paste the title/body/tags from `笔记.md`, upload `封面1.png` as the cover, and publish. If Wikimedia photos were used, keep the author credit in the caption.

## Scripts

| Script | Purpose | Status |
|---|---|---|
| `scripts/save_pack.py` | Creates `Desktop/Xiaohongshu/<property>/[<date>/]` and files the note and images; same-name folders are reused, never overwritten; supports `--root` | Working |
| `scripts/make_cover.py` | 2x2 collage: `--folder` takes the first four real photos, `--images` takes four AI images; 1080x1440 + outlined text | Working |
| `scripts/cover_real.py` | Wikimedia Commons photo search + title overlay; writes `credits.txt` | Working, network permitting |
| `scripts/cover_ai.py` | Title overlay on a single AI-generated base image | Working |

## Dependencies

Python 3, Pillow (`pip install -r requirements.txt`), `ImageGen` for AI base images, and internet access for public hotel data or Wikimedia images.

## Scheduled batch drafting

A recurring automation may draft one note per property per day. Rotate the angle (location / room / surroundings / photos / food / family), read the property's existing notes first, use `make_cover.py --folder` where real photos exist and `ImageGen` + `--images` otherwise, and file with `save_pack.py --date <today>`. **Never auto-publish.**

## Scope

This skill writes guest-facing promotional notes for hotels and guesthouses. It does not write revenue-management analysis, podcast or video scripts. For account positioning, topic research and post-launch review, use `xiaohongshu-content-ops`; the two skills complement each other.

## Rights and publishing

This package contains imported workshop material. No licence file was supplied with the download. Do not present it as wholly original work, and check redistribution rights before public release. See `THIRD_PARTY_NOTICES.md`. This repository does not grant an MIT licence over the imported content.
