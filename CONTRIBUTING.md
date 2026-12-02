# Contributing

Thank you. This repository is maintained by Oriental Horizon Hospitality. Both language versions live in this one folder; keep them in sync when you change behaviour.

## Ways to help

- Better compliance checks for Xiaohongshu notes
- Cross-platform font handling for the cover scripts
- New cover layouts, or a cleaner `--root` / folder naming option
- Translations, with the original attribution preserved
- Clearer tests and invented sample data

## How

1. Fork the repository, create a branch, make the change, open a pull request.
2. Say what changed and which platform/language you tested it on.
3. Run `python3 -m py_compile scripts/*.py` and make sure it passes.
4. Keep pull requests small and focused.

## Rules

1. **No auto-publishing.** Never add code that publishes, schedules posts, or bypasses a platform warning.
2. **No credentials.** Do not collect or store platform logins, cookies or tokens.
3. **No invented evidence.** Sample room types, prices and reviews must be clearly invented.
4. **No real hotel data in git.** Do not commit real guest photos, real exports, screenshots of back offices or personal data. `.gitignore` blocks common cases, but check your pull request yourself.
5. **Keep the rights note.** Any copy or fork must keep `THIRD_PARTY_NOTICES.md`; do not present the imported material as wholly original.
6. **One claim per evidence.** Do not say a platform or font path works unless you tested it; update the status table in `README.md` with what you actually ran.
