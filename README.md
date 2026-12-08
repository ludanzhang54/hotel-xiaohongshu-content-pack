# H07 Hotel Xiaohongshu Content Pack

**A skill that turns a hotel or guesthouse brief into a Xiaohongshu (RED) note pack: a compliant post, a cover image, and a filed folder — ready for the user to paste and publish by hand.**

> ### It never publishes for you
> It was verified on 2026-07-12 that scripted or scheduled publishing through `xiaohongshu-mcp` `publish_content` triggered an account risk warning. This skill only writes and files content. The last step — pasting into the Xiaohongshu app and tapping Publish — is always yours.

## What it does

- Takes a property name plus details (location, room types, selling points, price, real reviews).
- Drafts a guest-facing note: title (<= 20 characters), body (<= 1000 characters), six tags, banned-word self-check.
- Builds a 1080x1440 cover: a 2x2 collage of the property's own photos, AI-generated images, or an attributed Wikimedia photo.
- Files everything under `Desktop/Xiaohongshu/<property>/<Mmonth Dday>/` so repeat notes for the same property never overwrite each other.
- Keeps source attribution and never invents room types, scores or reviews.

Design choice: **assist the writing, not the posting.** This is a guest-acquisition content tool, not a revenue-management analysis tool. For account positioning, topic research and post-launch review, use `xiaohongshu-content-ops`.

## Quick start

```bash
pip install -r requirements.txt
python3 -m py_compile scripts/*.py
python3 scripts/make_cover.py --folder examples/sample_photos \
  --out /tmp/xhs_work/cover.png --title "Sample Hotel" --sub "Riverside" \
  --desc "A real-photo collage cover" --style gold
# Then follow SKILL.md step 2 for the note, and step 4 to file the pack:
python3 scripts/save_pack.py --hotel "Sample Hotel" \
  --note examples/example_payload.md --images /tmp/xhs_work/cover.png --date 2026-07-13
```

The sample photos folder is not shipped (hotel photos are the user's own). Point `--folder` at any folder of four images.

With your own hotel: let an AI assistant that can write files and run Python follow `SKILL.md`. Input fields are in `docs/DATA_FORMAT.md`; the exact output pack is in `docs/OUTPUT_FORMAT.md`.

## Repository layout

```
H07-hotel-xiaohongshu-content-pack/
├── SKILL.md                 # English skill (canonical)
├── SKILL.zh-CN.md           # Chinese skill (original language, retained)
├── README.md                # This file
├── README.zh-CN.md          # Chinese README
├── docs/
│   ├── DATA_FORMAT.md       # What to give the assistant
│   ├── DATA_FORMAT.zh-CN.md
│   ├── OUTPUT_FORMAT.md     # What the pack contains
│   └── OUTPUT_FORMAT.zh-CN.md
├── examples/
│   ├── example_payload.md   # Invented sample note
│   └── example_payload.zh-CN.md
├── scripts/
│   ├── make_cover.py        # 2x2 real/AI photo collage + title
│   ├── cover_ai.py          # Title on one AI base image
│   ├── cover_real.py        # Wikimedia photo + title + credits
│   └── save_pack.py         # File the pack by property and date
├── requirements.txt         # Pillow
├── CONTRIBUTING.md
├── THIRD_PARTY_NOTICES.md   # Source, credit, licence status
└── .gitignore
```

## Languages

English is the primary version (`SKILL.md`); the Chinese original is kept in full as `SKILL.zh-CN.md`. Install only one language version into your assistant's skills directory — installing both creates two skills with different names and duplicate triggers.

## GitHub layout

GitHub repositories are folders. This repo is one folder, with both language versions side by side — no separate repo or subfolder is needed:

```
H07-hotel-xiaohongshu-content-pack/     <- the repo
├── SKILL.md                            <- English version
├── SKILL.zh-CN.md                      <- Chinese version
├── README.md / README.zh-CN.md
├── docs/ ... examples/ ... scripts/ ...
└── THIRD_PARTY_NOTICES.md
```

## Risks, in plain words

- **Platform rules.** Auto-publishing and engagement bait can get an account warned. Draft only; publish manually.
- **Evidence.** The skill asks for missing details and never fills gaps with invented data. Give it real property information.
- **Images.** AI images are illustrative, not proof of what the room looks like. Wikimedia photos need the author credit in `credits.txt` and in the caption. Prefer the property's own photos.
- **No credentials.** The skill does not log in to any platform, read private data or store passwords.
- **Licence status.** See `THIRD_PARTY_NOTICES.md` before public release. This repository does not grant a licence over the imported original content.

## Contributing

Pull requests are welcome: better compliance checks, cross-platform font handling, new cover layouts, translations. Read `CONTRIBUTING.md`. Keep sample data invented; never commit a real hotel's photos or numbers.

## About the author

**Oriental Horizon Hospitality** helps hotels and the people who run them do better business, in China, Southeast Asia and beyond. The founder has 13 years in hotel revenue management with Hilton, IHG, Accor and Hyatt, and was Director of Revenue at a five-star hotel in Singapore.

**What we do**

- **Consulting**: business diagnosis, pricing and distribution for independent and branded hotels
- **Hands-on coaching**: we work alongside owners and teams until the changes actually work
- **Training**: practical training open to anyone in hospitality, from owners and hotel teams to students, including how to use AI in daily work
- **Open source**: free AI skills for hotels, open for anyone to use and adapt

**Operating track record**: our company took over a four-star hotel in a tier-3 Chinese city and turned an annual loss of about RMB 1.8M into a profit of about RMB 2M the following year. The founder also ran a seaside guesthouse that was the market leader in its local market for five consecutive years.

**Free consultation: tell us your situation and we will tell you honestly whether we can help.**

- LinkedIn: https://www.linkedin.com/in/ludan-zhang54/
- X: https://x.com/HotelAI_Ludan
- Company website: https://orientalhorizon.com.cn
- GitHub: https://github.com/ludanzhang54
- WeChat: Oriental_Horizon
- WhatsApp: +65 86796635
- Email: ludanzhang54@gmail.com
- Podcast: search 《张小姐看酒店生意》 on each platform

## Credit and licence

This package is adapted from a publicly available hotel-AI workshop package (retrieved 2026-12-02); the original wording, examples and scripts remain their original authors'. See `THIRD_PARTY_NOTICES.md` for what was changed.

The "Open source" item in the author section above describes the author's other repositories, which use the MIT licence. This repository carries no licence file of its own.
