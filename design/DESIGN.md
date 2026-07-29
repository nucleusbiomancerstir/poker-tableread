# Tableread — design spec

Tableread is a free poker HUD with a professional look: per-seat stat boxes over a 6-max table, a right panel with the
selected opponent, pot odds and outs, and a room-rules guard. The main screen is the approved reference
(`_redesign/v2/tableread.png`, 1240×780) ported 1:1 to a 1280×800 window. All tokens live in `design/tableread.css`.

## Palette

| Token | Hex | Use |
|---|---|---|
| `--bg` | `#08090b` | window background |
| `--panel` | `#0f1114` | right panel, cards |
| `--panel-2` | `#15181c` | stat cells, inputs |
| `--line` / `--line-2` | `#22262c` / `#2d3238` | 1px hairlines, dividers |
| `--text` / `--text-2` / `--text-3` | `#eef1f4` / `#a2a9b2` / `#646b74` | primary, secondary, quiet text |
| `--acc` | `#46e8ff` | the one accent: ice cyan (active tab, live dot, selected seat, stat highlights) |
| `--acc-ink` | `#03161a` | text on accent fills |
| `--felt` / `--felt-line` / `--rail` | `#163430` / `#24504a` / `#0c0e10` | table felt, felt edge, rail |
| `--h` `--d` `--c` `--s` | `#e5484d` `#3e8bff` `#2fb36d` `#15171a` | four-colour deck: hearts, diamonds, clubs, spades |

No gradients, no glow, no blur, no blurred shadows. Status colours appear only on cards.

## Type

- One family: `"SF Pro","SF Pro Display","SF Pro Text",-apple-system,BlinkMacSystemFont,"Segoe UI Variable","Segoe UI",system-ui,sans-serif`.
- Signature: condensed numerals (`font-stretch:72%`, class `.n`; 80% in the big stat cells) with tabular figures, so
  stat boxes stay narrow over the table.
- Sizes: 13px body, 11px uppercase section labels (+0.09em), 20px opponent name, 24px big stats. Tracking about 0;
  at most −0.01em on headings.

## Layout and radii

- Window 1280×800: 46px title bar (mark, brand, live status, tabs, frameless Windows controls on the right), 754px body.
- Live screen: table area on the left, 328px right panel (`.side`) with sections split by hairlines.
- Radii: 6px cells and cards, 4–5px chips and the mark, 8–9px larger panels, 2px bars; the felt is a rounded oval.

## Screens (`design/app.html#screen=<id>`)

| Screen | Purpose |
|---|---|
| `live` (main) | 6-max table with a stat box under each opponent (VPIP / PFR / 3-bet), the selected opponent, pot odds and outs, room-rules state |
| `player` | one opponent: three big stats, a plain-words read, notes, tag |
| `layout` | build the stat box: drop stat chips into a preview box |
| `rooms` | room rules list: allowed / paused / check, with the date the list was checked |
| `import` | hand-history folders, hands imported, auto-import |
| `settings` | overlay opacity, text size, hide hotkey, "data stays local" |

## Components

- Stat box: three condensed numbers per seat, sample size in quiet text; selected seat outlined in the accent.
- Big stat grid (`.big`): three cells separated by 1px lines.
- Stat rows (`.rw`): label, 4px bar with a marker for the typical range.
- Cards: four-colour deck drawn in HTML; board in the middle of the felt, pot above it.
- Room state pill: Live / Paused / Check.
- Line icons only, 1.5–1.8 stroke; no emoji.

## Motion

- `#screen=live&demo=hand`: a hand plays street by street; stats and pot odds update with short cross-fades.
- `#screen=layout&demo=build`: stat chips move into the preview box one by one.
- `#screen=live&demo=pause`: a room that bans HUDs comes to the front, the stat boxes fade out and the panel shows Paused.
- Deterministic: every animation is driven by the render seek, so loops are seamless. Nothing bounces or flashes.

## Assets and rendering

- From the workspace root: `python _design-system/render.py tableread` (or `python design/render.py .` from the repo
  root). `design/render.py` is an unchanged copy of the shared script. It runs every job in `design/render.json`.
- `python design/marketing/gen_banner.py` writes `assets/banner.svg` (CSS keyframes only, no scripts, system font
  stack) and `design/marketing/banner.html`, the source of `assets/banner.png`. `banner-fit.json` holds measured text widths.
- `design/marketing/social.html` is the 1280×640 card and uses a screenshot, so render screenshots first.
- `assets/logo.svg` is the mark from the top-left corner on a rounded tile (512×512); `python _design-system/make_ico.py tableread`
  writes `assets/icon.ico`.

| Asset | Size |
|---|---|
| `assets/screenshots/*.png` (6) | 2560×1600 |
| `assets/gifs/poker-hud-stats-pot-odds-live.gif` | 960×600, 6.5 s, 15 fps |
| `assets/gifs/poker-hud-stat-box-builder.gif` | 960×600, 6.5 s, 15 fps |
| `assets/gifs/poker-hud-pauses-on-rooms-that-ban-huds.gif` | 960×600, 6 s, 15 fps |
| `assets/banner.png` | 2560×800 |
| `assets/social-preview.png` | 1280×640 |

## Fonts and images

- Fonts are named by family only, Apple family first, then the system stack. No font is linked, embedded or shipped.
  Apple font files are used for the renders only; they live outside the repo and the render script adds them when present.
- Apple licenses these fonts for mock-ups of software on Apple platforms. Tableread also targets Windows and Linux:
  decide before publishing whether to keep these renders or re-render with the system font.
- Everything else is drawn in HTML/SVG in this repo: table, cards, chips, icons, charts. No third-party images, no
  poker-room logos or brand colours, no client screenshots. Room names are plain text; player names are invented.

## Verify before publishing

1. **Room rules** in README, `llms.txt` and the `rooms` screen (GGPoker, CoinPoker, WPT Global ban third-party HUDs;
   PokerStars published list only; partypoker bans tracker HUDs; iPoker, WPN/ACR, 888poker, Winamax reported to allow
   trackers). Re-read every room's own page in the week of launch.
2. **Live pot odds** depend on the room writing each action to disk during the hand; confirm which rooms do.
3. **Hand-history formats** that version 1.0 really reads.
4. **Typical stat ranges** in the README glossary (VPIP, PFR, 3-bet, AF, c-bet, WTSD) are common rules of thumb.
5. **Pot odds and outs** on the screens: recheck against the shown pot, bet and board if any number changes.
6. **Comparison table** (PokerTracker 4, Hold'em Manager 3, Hand2Note, DriveHUD): check their own pages before adding ticks; prices stay "paid".
7. **Help and legal lines**: BeGambleAware, GamCare, 1-800-GAMBLER, 18+, legality sentence.
8. **Name availability** of "Tableread", installer file names and system requirements.
