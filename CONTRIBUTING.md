# Contributing to Tableread

Thanks for helping with Tableread, the free poker HUD. Bug reports, hand-history samples, room-rule updates, translations, docs and code are all welcome.

## Before you start
- Search [issues](https://github.com/nucleusbiomancerstir/poker-tableread/issues) and [Discussions](https://github.com/nucleusbiomancerstir/poker-tableread/discussions) first.
- For anything bigger than a small fix, open an issue so the approach is agreed before you write code.

## Lines this project does not cross
A pull request that does any of the following will be closed, however well it is written:
- Advice during a hand: solver output, ranges, "call" or "fold", bet sizing suggestions, anything that plays for the user.
- Reading a poker client: screen capture, OCR, memory reading, injected code, automated clicks.
- Hands the user did not play: shared, bought or mined databases, observed tables, uploads of any kind.
- Getting around a room's rules: hiding from a client, renaming the process, anything whose purpose is to avoid detection, or a default that turns the overlay on where the list says Paused.

## Reporting a bug
Use the **Bug report** template. The most useful things to include:
- Tableread version, operating system, the room and its client version.
- For import problems: a hand history that fails. **Remove or replace real screen names first** (your own and other players').
- For overlay problems: screen scaling, number of monitors, windowed or tiled tables.

## Reporting a rule change
Rooms change their rules. If the list is wrong, open an issue with:
- the room, the new rule, and the date it takes effect;
- a link to **the room's own page or announcement** (news articles are useful context, but the room's page decides).

## Development setup
```bash
git clone https://github.com/nucleusbiomancerstir/poker-tableread
cd tableread
# app source lives in /app (Tauri 2 + Rust + TypeScript, SQLite database)
npm install
npm run tauri dev
```

## What a good pull request looks like
- One topic per PR, with a short description and a linked issue.
- Parser changes come with a test file: an anonymised hand history and the stats it must produce.
- Stat definitions follow `README.md` → Glossary. If you change a definition, change the glossary in the same PR.
- No new network requests without discussion. Tableread is offline-first: the only requests are the update check and the rules list.
- UI changes follow `design notes` (SF Pro by family name with the system stack after it, one flat accent `#46e8ff`, flat fills only, no blurred shadows, no emoji in the UI). Re-render the screenshots with `python design/render.py .`
- Update `CHANGELOG.md` under **Unreleased**.

## Translations
UI strings are in `app/src/i18n/<lang>.json`. Copy `en.json`, translate it and open a PR. Keep stat names players use in English (VPIP, PFR, 3-bet, AF, WTSD) and all room names as they are.

## Code of conduct
Be kind, assume good intent, keep discussions about the work. Harassment of any kind is not tolerated.

By contributing you agree that your contribution is licensed under the MIT License.
