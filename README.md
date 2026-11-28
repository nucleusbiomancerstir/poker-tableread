<div align="center">

<a href="https://github.com/nucleusbiomancerstir/poker-tableread/releases/latest"><img src="assets/banner.svg" width="100%" alt="Tableread free poker HUD: a stat box under an opponent shows VPIP 41, PFR 8 and 3-bet 2 while the pot odds panel shows 4.0 to 1 and 20.0% equity needed"></a>

<h1>Tableread — Free Poker HUD for Windows, macOS &amp; Linux</h1>

Tableread is a free, open-source poker HUD for Windows, macOS and Linux that shows opponent stats and pot odds over your table, built only from your own hand histories.

A **poker HUD overlay** with six numbers per opponent, a **pot odds** panel that does the arithmetic, and a room-rules guard that pauses it where HUDs are banned. No account, no cloud, no shared database, no advice during a hand.

[![Latest release of Tableread](https://img.shields.io/github/v/release/nucleusbiomancerstir/poker-tableread?style=flat-square&labelColor=0f1114&color=46e8ff&label=release)](https://github.com/nucleusbiomancerstir/poker-tableread/releases/latest)
[![Tableread total downloads](https://img.shields.io/github/downloads/nucleusbiomancerstir/poker-tableread/total?style=flat-square&labelColor=0f1114&color=22262c&label=downloads)](https://github.com/nucleusbiomancerstir/poker-tableread/releases)
[![Tableread GitHub stars](https://img.shields.io/github/stars/nucleusbiomancerstir/poker-tableread?style=flat-square&labelColor=0f1114&color=22262c)](https://github.com/nucleusbiomancerstir/poker-tableread/stargazers)
[![MIT licence](https://img.shields.io/badge/licence-MIT-22262c?style=flat-square&labelColor=0f1114)](LICENSE)
![Windows, macOS and Linux](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-22262c?style=flat-square&labelColor=0f1114)
[![Tableread community chat](https://img.shields.io/badge/chat-Discord-22262c?style=flat-square&labelColor=0f1114)](https://github.com/DISCORD_INVITE)

[![Download Tableread poker HUD for Windows](https://img.shields.io/badge/Download%20for-Windows-46e8ff?style=for-the-badge&labelColor=0f1114)](https://github.com/nucleusbiomancerstir/poker-tableread/releases/latest/download/poker-tableread.zip)
[![Download Tableread poker HUD for macOS](https://img.shields.io/badge/Download%20for-macOS-46e8ff?style=for-the-badge&labelColor=0f1114)](https://github.com/nucleusbiomancerstir/poker-tableread/releases/latest/download/poker-tableread.zip)
[![Download Tableread poker HUD for Linux](https://img.shields.io/badge/Download%20for-Linux-46e8ff?style=for-the-badge&labelColor=0f1114)](https://github.com/nucleusbiomancerstir/poker-tableread/releases/latest/download/poker-tableread.zip)

**English** · [Español](README.es.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [简体中文](README.zh-CN.md) · [ไทย](README.th.md)

<img src="assets/gifs/poker-hud-stats-pot-odds-live.gif" width="92%" alt="Poker HUD overlay live: the side panel follows the opponent in the hand, the turn card lands, a $6.25 bet arrives and the pot odds panel shows 4.0 to 1 with 20.0% equity needed">

</div>

<a id="at-a-glance"></a>
## At a glance

| | |
|---|---|
| **What it is** | A desktop poker HUD: a small stat box under every opponent and a pot odds panel, drawn over your own table |
| **Price and licence** | Free, open source under MIT. No ads, no account, no paid tier |
| **Platforms** | Windows 10 / 11 (x64), macOS 12+ (Apple Silicon and Intel), Linux x64 (AppImage, .deb) |
| **Where the numbers come from** | Your own hand-history files and nothing else. No shared or bought databases, no datamining, no capture of the client's screen |
| **What it shows** | VPIP, PFR, 3-bet, AF, one standout stat and the hand count per opponent; pot odds, equity needed and outs for you |
| **What it never does** | No advice during a hand, no solver output, no bot, no clicks on your behalf |
| **Room rules** | A built-in, dated list. Paused on rooms that ban HUDs, on only where trackers are reported allowed (at time of writing, late 2026) |
| **Alternative to** | The HUD part of PokerTracker 4, Hold'em Manager 3, Hand2Note and DriveHUD |
| **Version** | 1.0.0 |

<a id="contents"></a>
## Field manual: contents

1. [What you see on the table](#on-the-table)
2. [The stat box, part by part](#stat-box)
3. [Glossary of HUD stats](#glossary)
4. [Pot odds: the arithmetic](#pot-odds)
5. [Rooms and rules](#rooms)
6. [The rest of the kit](#kit)
7. [Screens](#screens)
8. [Download and install](#download)
9. [First session](#quick-start)
10. [Tableread and the paid trackers](#compare)
11. [Who it is for](#use-cases)
12. [FAQ](#faq)
13. [Roadmap](#roadmap) · [Built with](#built-with) · [Contributing](#contributing) · [Licence and disclaimers](#licence) · [Play responsibly](#responsible-play)

<a id="on-the-table"></a>
## 1. What you see on the table

<img src="assets/screenshots/free-poker-hud-overlay.png" width="100%" alt="Free poker HUD overlay on a 6-max table: stat boxes with VPIP, PFR and 3-bet under each opponent, and a side panel with opponent stats, pot odds and room rules">

Two things are on screen while you play.

**Over the table:** one stat box under each opponent's name plate. Nothing else is drawn on the poker client.

**Beside the table:** Tableread's own panel, in four parts, top to bottom.

| Part of the panel | What it holds | In the screenshot |
|---|---|---|
| **Opponent in hand** | The player you are up against, with the three main numbers large and four post-flop habits as bars. The tick on each bar is the average of the opponents in your own database at that stake | Fjord_44, 612 hands: 41 / 8 / 2, went to showdown 37% against a pool of 28% |
| **Pot odds** | The price of the call in front of you, the equity that price needs, and your outs | Call $6.25 to win $25.00: 4.0 to 1, 20.0% needed; 9 outs to the flush, 19.6% to hit on the river |
| **Tables** | Every table Tableread is following | Table 1 in a hand, Table 2 waiting |
| **Room rules** | Three switches and the time the rules list was last checked | Stat boxes on, pot odds on, pause on rooms that ban HUDs on |

The cyan border marks one seat at a time: the opponent still in the hand with you, the same one the panel is showing.

<a id="stat-box"></a>
## 2. The stat box, part by part

```
┌──────────────────────────────┐
│ 41 / 8 / 2              FISH │   line one: VPIP / PFR / 3-bet, and the tag
│ AF 1.1   WTSD 37   612       │   line two: aggression, standout stat, hands
└──────────────────────────────┘
```

| # | Part | Example | How to read it |
|---|---|---|---|
| 1 | First number, **VPIP** | `41` | Plays 41 of every 100 hands |
| 2 | Second number, **PFR** | `8` | Raises before the flop in 8 of 100 |
| 3 | Third number, **3-bet** | `2` | Re-raises an open 2 times in 100 chances |
| 4 | **Tag** in the corner | `FISH` | One word for the three numbers. Set automatically from VPIP, PFR and AF once there are 100 hands; you can set your own |
| 5 | Line two, first: **AF** | `AF 1.1` | Bets and raises about as often as it calls after the flop |
| 6 | Line two, middle: **standout** | `WTSD 37` | The one stat where this player differs most from your pool. It changes from player to player: `CB 61` for one, `F3B 52` for another |
| 7 | Line two, last: **hands** | `612` | Sample size. Under 100 hands the box is dimmed, because the numbers are still noise |
| 8 | **Cyan border** | | The opponent in your hand |

Read line one first. `41 / 8 / 2` is a player who enters four pots in ten, almost never raises and almost never re-raises: loose and passive. `24 / 19 / 7` on the next seat is a regular. `13 / 11 / 4` is waiting for big hands. Line two is for the second look.

Six stats fit in the box, and that is the point: a number you cannot read in a glance is a number you will not use.

<a id="glossary"></a>
## 3. Glossary of HUD stats

The stats Tableread can put in the box. Ranges are rough guides for six-max no-limit hold'em cash games, not rules; they shift with stake and table size.

| Stat | In the box | One-line meaning | Typical range | Outside the range |
|---|---|---|---|---|
| **VPIP** | first number | Voluntarily put money in pot: how often a player puts chips in before the flop by choice (posting a blind does not count) | 20–28 | 35+ plays too many hands; under 16 plays very few |
| **PFR** | second number | Preflop raise: how often they raise before the flop | 16–23 | Far below VPIP: calls a lot, raises little |
| **3-bet** | third number | How often they re-raise when someone has already raised | 6–10 | Under 4: only the strongest hands; 12+: re-raises light |
| **AF** | `AF 2.8` | Aggression factor after the flop: (bets + raises) ÷ calls | 2–3 | Under 1.5 passive; over 4 very aggressive |
| **C-bet** | `CB 61` | Continuation bet: how often the preflop raiser bets the flop, in % | 50–70 | Lower: gives up often; higher: bets almost every flop |
| **WTSD** | `WTSD 37` | Went to showdown: share of flops seen that reach showdown, in % | 24–30 | 33+: calls down light; under 22: folds before showdown |
| **Fold to c-bet** | panel | How often they fold when facing a continuation bet, in % | 40–55 | Lower: hard to push off a hand |
| **Fold to 3-bet** | `F3B 52` | How often an opener folds when re-raised, in % | 50–65 | Higher: opens wide and gives up |
| **Hands** | last number | How many hands the stats are built from | — | Under 100: do not trust any of it |

How many hands is enough? As a rule of thumb, VPIP and PFR settle after about 100 hands, 3-bet after several hundred, and post-flop stats such as c-bet and WTSD need a thousand or more.

<a id="pot-odds"></a>
## 4. Pot odds: the arithmetic

The pot odds panel does one calculation and shows its working.

```
pot odds        = (pot + bet) : call          $18.75 + $6.25 = $25.00   →   $25.00 : $6.25 = 4.0 : 1
equity needed   = call ÷ (pot + bet + call)   $6.25 ÷ $31.25            =   20.0%
chance to hit   = outs ÷ unseen cards         9 ÷ 46 on the river       =   19.6%
```

In the screenshot you hold A♥ J♥ on K♠ 9♥ 4♥ 2♣. Nine hearts are left among the 46 cards you cannot see. The panel puts the two percentages next to each other and stops there: what to do with them is your decision, during the hand and after it.

Two tables worth knowing by heart. Both are plain arithmetic.

| Bet you face | Pot odds | Equity needed |
|---|---|---|
| ¼ pot | 5.0 : 1 | 16.7% |
| ⅓ pot | 4.0 : 1 | 20.0% |
| ½ pot | 3.0 : 1 | 25.0% |
| ⅔ pot | 2.5 : 1 | 28.6% |
| ¾ pot | 2.3 : 1 | 30.0% |
| Pot | 2.0 : 1 | 33.3% |
| 2× pot | 1.5 : 1 | 40.0% |

| Draw | Outs | Hit on the river (from the turn) | Hit by the river (from the flop) |
|---|---|---|---|
| Gutshot | 4 | 8.7% | 16.5% |
| Two overcards | 6 | 13.0% | 24.1% |
| Open-ended straight draw | 8 | 17.4% | 31.5% |
| Flush draw | 9 | 19.6% | 35.0% |
| Flush draw + gutshot | 12 | 26.1% | 45.0% |
| Flush draw + open-ender | 15 | 32.6% | 54.1% |

**Where the pot and the bet come from.** From the hand history the room's client writes to disk. Tableread never captures the table window and never reads the client's memory. A room that writes each action as the hand is played gives you live pot odds; a room that writes the hand only when it is over cannot, and there the panel shows the bet-size table above as a reference card.

<a id="rooms"></a>
## 5. Rooms and rules

<img src="assets/gifs/poker-hud-pauses-on-rooms-that-ban-huds.gif" width="100%" alt="Poker HUD room rules: a table on a room that bans HUDs comes to the front, the stat boxes disappear and Tableread shows Paused">

Rooms do not agree about HUDs, and they change their minds. Tableread carries a dated list and checks it before it draws anything. Three states:

- **Allowed.** Stat boxes and pot odds are on.
- **Check.** Off until you confirm that you have read the room's own rules.
- **Paused.** Nothing is drawn and nothing is read while that room's table is in front.

The list at time of writing (late 2026), from the rooms' public announcements and poker-news reports collected on 27 November 2026:

| Room or network | Third-party HUDs, late 2026 | Tableread |
|---|---|---|
| **GGPoker** | Banned. All third-party software, HUDs included; announced 15 October 2026, and from 1 December 2026 the client is reported to detect prohibited tools and ask you to close them | Paused |
| **PokerStars** | Only the tools on its published list. Tableread is a new tool and is not on that list | Paused |
| **CoinPoker** | HUDs and trackers banned since 9 June 2026 | Paused |
| **WPT Global** | Third-party software prohibited, trackers included | Paused |
| **partypoker** | Tracker HUDs banned since 2019 | Paused |
| **Winamax** | Trackers reported allowed next to its own HUD (no official 2026 policy page found) | Allowed |
| **iPoker network** | Trackers reported allowed; the network has its own HUD (current prohibited list not read) | Allowed |
| **888poker** | Third-party HUDs reported allowed next to its own (secondary sources only) | Allowed |
| **WPN / ACR** | Trackers reported allowed; ScreenShield table protection has been on by default since 4 November 2026 and its effect on HUDs is unconfirmed | Check |
| **Any other room** | Unknown to the list | Check |

Three things this table is not:

1. **It is not permission.** Several rows rest on secondary sources. Read the room's own rules before you play, and again when they change.
2. **It is not a workaround.** Paused means the overlay is off. Where a room bans third-party software altogether, do not leave Tableread running next to its client at all: quit it before you sit down. The paused panel has a *Quit Tableread* button for that.
3. **It is not a promise about your account.** Using any HUD where the room forbids it can get an account warned or closed. No tool can change that, and this one does not claim to.

<img src="assets/screenshots/poker-room-hud-rules.png" width="100%" alt="Poker room HUD rules list: iPoker, Winamax and 888poker allowed, WPN checked, PokerStars, GGPoker, CoinPoker, WPT Global and partypoker paused, each with the date checked">

<a id="kit"></a>
## 6. The rest of the kit

### One opponent, in plain words

<img src="assets/screenshots/poker-opponent-stats-player.png" width="100%" alt="Poker opponent stats page: VPIP 41, PFR 8 and 3-bet 2 in large numerals, a plain-words read, notes and a player tag">

Click a stat box to open the player. Three numbers large enough to read from across the room, each next to your pool's average. Under them, the same numbers as sentences: *plays a lot of hands and rarely raises; calls continuation bets more than most; goes to showdown more than most.* Your own notes and the tag sit on the right. It describes hands that were played. It never says how to play the next one.

### Build the stat box

<img src="assets/gifs/poker-hud-stat-box-builder.gif" width="100%" alt="Building a poker HUD stat box: AF, a standout stat and the hand count are dragged from a tray into the box and the preview on the table updates">

Drag a stat from the tray into a slot; drag it out to remove it. Line one takes three bare numbers, line two takes three labelled ones. The preview on the right is the box at its real size on felt. **Standout** is a slot that picks, for each player, the stat furthest from your pool.

### Import your hand histories

<img src="assets/screenshots/poker-hand-history-import.png" width="100%" alt="Poker hand history import: 48,210 hands in the database from three watched folders, with auto-import switched on">

Point Tableread at the folders where your poker client saves hand histories. It reads what is there, then watches the folders: a finished hand is in your database a few seconds after it ends. One number tells you how much the HUD knows: 48,210 hands, 1,906 opponents in the example.

### Make it sit quietly on the table

<img src="assets/screenshots/poker-hud-overlay-settings.png" width="100%" alt="Poker HUD overlay settings: opacity 88%, text size 12.5 px, a hide hotkey and a note that data stays local">

Opacity, text size, and one hotkey (`Ctrl` + `Shift` + `H`) that hides every box and the pot odds at once. The settings page also says where your data is: one database file in a folder on your PC.

<a id="screens"></a>
## 7. Screens

<table>
<tr>
<td width="33%"><img src="assets/screenshots/free-poker-hud-overlay.png" width="100%" alt="Tableread live screen: poker HUD overlay with stat boxes and pot odds"><br><sub><b>Live.</b> Stat boxes, opponent panel, pot odds.</sub></td>
<td width="33%"><img src="assets/screenshots/poker-opponent-stats-player.png" width="100%" alt="Tableread player screen: opponent stats VPIP, PFR, 3-bet with a plain-words read"><br><sub><b>Player.</b> Three numbers, a read, notes, tag.</sub></td>
<td width="33%"><img src="assets/screenshots/poker-hud-stat-box-layout.png" width="100%" alt="Tableread stat box screen: drag HUD stats into a six-slot box"><br><sub><b>Stat box.</b> Six slots, a tray of stats.</sub></td>
</tr>
<tr>
<td width="33%"><img src="assets/screenshots/poker-room-hud-rules.png" width="100%" alt="Tableread rooms screen: which poker rooms allow a HUD, with the date checked"><br><sub><b>Rooms.</b> Allowed, check, paused, with dates.</sub></td>
<td width="33%"><img src="assets/screenshots/poker-hand-history-import.png" width="100%" alt="Tableread import screen: hand history folders and hands imported"><br><sub><b>Import.</b> Folders, hands, auto-import.</sub></td>
<td width="33%"><img src="assets/screenshots/poker-hud-overlay-settings.png" width="100%" alt="Tableread settings screen: overlay opacity, text size and hide hotkey"><br><sub><b>Settings.</b> Opacity, size, hotkey, local data.</sub></td>
</tr>
</table>

<a id="download"></a>
## 8. Download and install

| Platform | Package | Notes |
|---|---|---|
| **Windows 10 / 11** (x64) | [`poker-tableread.zip`](https://github.com/nucleusbiomancerstir/poker-tableread/releases/latest/download/poker-tableread.zip) · [portable `.zip`](https://github.com/nucleusbiomancerstir/poker-tableread/releases/latest/download/poker-tableread.zip) | Uses the WebView2 runtime that ships with Windows 11; the installer adds it on Windows 10 if it is missing |
| **macOS 12+** (Apple Silicon and Intel) | [`poker-tableread.zip`](https://github.com/nucleusbiomancerstir/poker-tableread/releases/latest/download/poker-tableread.zip) | Asks for the Accessibility permission, used only to follow the position of the table window |
| **Linux** (x64) | [`AppImage`](https://github.com/nucleusbiomancerstir/poker-tableread/releases/latest/download/poker-tableread.zip) · [`.deb`](https://github.com/nucleusbiomancerstir/poker-tableread/releases/latest/download/poker-tableread.zip) | X11 session. Poker clients on Linux usually run under Wine |

**System requirements:** a 64-bit system, 4 GB of RAM, about 50 MB of disk for the app plus roughly 4 MB per thousand hands in the database. No GPU needed. Checksums are in `SHA256SUMS.txt` on every release; every release is listed on the [releases page](https://github.com/nucleusbiomancerstir/poker-tableread/releases/latest).

<a id="quick-start"></a>
## 9. First session

1. **Give it hands.** Open *Import*, add the folder where your poker client saves hand histories, and let it read. Your existing hands become opponent stats in a minute or two.
2. **Check the room.** Open *Rooms*. If your room says *Allowed*, you are set. If it says *Check*, read the room's rules first and confirm. If it says *Paused*, Tableread stays off there, and it should.
3. **Sit down.** Open a table. A stat box appears under each opponent you have hands on, and the panel follows the hand. Press `Ctrl` + `Shift` + `H` whenever you want a clean table.

<a id="compare"></a>
## 10. Tableread and the paid trackers

PokerTracker 4, Hold'em Manager 3, Hand2Note and DriveHUD are full trackers: databases with reports, graphs, filters and leak analysis, each with a HUD attached. Tableread is only the HUD. The table below is cautious on purpose and reflects what could be confirmed at time of writing (late 2026); check each vendor's site before you decide.

| | Tableread | PokerTracker 4 | Hold'em Manager 3 | Hand2Note | DriveHUD |
|---|---|---|---|---|---|
| **Price** | Free | Paid | Paid | Paid plans; check vendor for a free edition | Paid |
| **Open source** | ✅ MIT | — | — | — | — |
| **HUD over the table** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Reports, graphs, leak analysis** | — | ✅ | ✅ | ✅ | ✅ |
| **Windows** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **macOS** | ✅ | ✅ | check vendor | check vendor | check vendor |
| **Linux** | ✅ | check vendor | check vendor | check vendor | check vendor |
| **Built-in room-rules list that pauses the HUD** | ✅ | check vendor | check vendor | check vendor | check vendor |
| **Stats per box** | Six, on purpose | Configurable | Configurable | Configurable | Configurable |

If you want a free alternative to the HUD in PokerTracker 4, Hold'em Manager 3, Hand2Note or DriveHUD and you do not need their reports, Tableread covers that part. If you want to study your own game after a session, graphs, filters and all, a tracker is the right tool and Tableread is not trying to be one.

<a id="use-cases"></a>
## 11. Who it is for

- **A free poker HUD for micro stakes.** At NL2 to NL50 a paid tracker can cost more than a month of winnings. Six numbers per opponent are enough to tell a calling station from a regular.
- **A poker HUD for Mac or Linux.** One build for Apple Silicon and Intel, an AppImage and a .deb for Linux.
- **A pot odds overlay while you learn the arithmetic.** The panel shows the ratio, the equity it needs and your outs, so the numbers become familiar before you can do them in your head.
- **A simple HUD with fewer stats.** If a wall of thirty numbers per seat never helped you, start with six.
- **Opponent stats and notes in one place.** Tags and notes live next to the numbers and stay on your PC.
- **A HUD that knows where it is not welcome.** If you play on several rooms, the rules list keeps the overlay off on the ones that ban it.

<a id="faq"></a>
## 12. FAQ

<details>
<summary><b>Is Tableread really a free poker HUD?</b></summary>

Yes. It is free and open source under the MIT licence, with no ads, no account, no trial period and no paid tier. The code and the installers are on GitHub.
</details>

<details>
<summary><b>Is a poker HUD allowed? Is using one cheating?</b></summary>

It depends on the room. A HUD that shows statistics from hands you played yourself is allowed on some rooms and banned on others, and the rules change. At time of writing (late 2026), GGPoker, CoinPoker and WPT Global ban third-party HUDs and trackers, partypoker bans tracker HUDs, and PokerStars permits only the tools on its published list; Winamax, the iPoker network, 888poker and WPN/ACR are reported to allow trackers. Read your room's own rules before you play. See <a href="#rooms">Rooms and rules</a>.
</details>

<details>
<summary><b>Does Tableread work on GGPoker?</b></summary>

No. GGPoker bans all third-party software, HUDs included, so Tableread is paused there: no stat boxes, no pot odds, nothing read from the table. From 1 December 2026 the GGPoker client is reported to detect prohibited tools and ask you to close them, so quit Tableread before you open it.
</details>

<details>
<summary><b>Does Tableread work on PokerStars?</b></summary>

No, not at time of writing. PokerStars permits only the tools on its published list, and Tableread is a new tool that is not on it, so the overlay is paused on PokerStars tables.
</details>

<details>
<summary><b>Can I get banned for using Tableread?</b></summary>

Yes, if you use it, or any HUD, on a room that forbids HUDs. Tableread does not hide from poker clients and does not claim to be safe everywhere. What it does is keep a dated rules list, stay off on rooms that ban HUDs and pause itself when one of their tables is in front. The pause is a switch, on by default, because a list can be out of date in either direction; if you turn it off, following the room's rules is entirely on you. The room's own rules always come first.
</details>

<details>
<summary><b>Where do the stats come from? Is there a shared database?</b></summary>

Only from your own hand histories: the files your poker client saves for hands you were dealt into. There is no shared database, no bought or mined hands and no upload. An opponent you have never played has no stat box.
</details>

<details>
<summary><b>Does it tell me what to do in a hand?</b></summary>

No. Tableread shows what opponents did in past hands and the price of the call in front of you. It has no solver, no ranges, no "call" or "fold" and no bot. The read on the player page is a description of past play, not advice.
</details>

<details>
<summary><b>How does it know the pot size without reading the screen?</b></summary>

From the hand history the client writes to disk. Tableread never captures the table window and never reads the client's memory; it only follows the window's position so the boxes sit in the right place. If a room writes the hand only after it ends, the panel has nothing live to read and shows a bet-size reference table instead.
</details>

<details>
<summary><b>What do VPIP, PFR and 3-bet mean?</b></summary>

VPIP is how often a player puts money in before the flop by choice, PFR is how often they raise before the flop, and 3-bet is how often they re-raise a raise. `41 / 8 / 2` means plays 41% of hands, raises 8%, re-raises 2%: a loose, passive player. The full list is in the <a href="#glossary">glossary</a>.
</details>

<details>
<summary><b>How many hands do I need before the stats mean anything?</b></summary>

About 100 hands for VPIP and PFR, several hundred for 3-bet, and a thousand or more for post-flop stats such as c-bet and WTSD. Tableread shows the hand count in every box and dims boxes with fewer than 100 hands.
</details>

<details>
<summary><b>Which hand histories can it import?</b></summary>

Version 1.0.0 imports the hand-history files of the rooms marked Allowed in its list: iPoker network, Winamax and 888poker. It reads files only; it does not connect to any room. More formats are on the roadmap.
</details>

<details>
<summary><b>Does my data leave my PC?</b></summary>

No. The database is one file on your computer. The only connections Tableread makes are a check for a new version and for a newer rules list; both only download, and both can be switched off.
</details>

<a id="roadmap"></a>
## 13. Roadmap

- [x] Stat boxes with six slots, tag and sample-size dimming
- [x] Opponent panel with pool averages from your own database
- [x] Pot odds, equity needed and outs
- [x] Room-rules list with Allowed, Check and Paused
- [x] Player page with a plain-words read, notes and tags
- [x] Import and auto-import for iPoker, Winamax and 888poker hand histories
- [ ] Stats by position in a pop-up on click
- [ ] Tournament stat set
- [ ] Omaha stats
- [ ] More hand-history formats, for rooms whose rules allow a HUD
- [ ] App interface in Spanish, Arabic, Hindi, Chinese and Thai
- [ ] Packages for winget, Homebrew and Flathub

Ideas and votes: [Discussions](https://github.com/nucleusbiomancerstir/poker-tableread/discussions/categories/ideas).

<a id="built-with"></a>
## Built with

![Tauri 2](https://img.shields.io/badge/Tauri-2-22262c?style=flat-square&labelColor=0f1114)
![Rust](https://img.shields.io/badge/Rust-parser%20and%20stats-22262c?style=flat-square&labelColor=0f1114)
![SQLite](https://img.shields.io/badge/SQLite-local%20database-22262c?style=flat-square&labelColor=0f1114)
![TypeScript](https://img.shields.io/badge/TypeScript-interface-22262c?style=flat-square&labelColor=0f1114)

A Tauri 2 shell, a Rust core that parses hand histories and computes the stats, and a single SQLite file for the database. The overlay is a transparent, click-through window placed over the table. The design source for every screen is in [`design/`](design/DESIGN.md).

<a id="contributing"></a>
## Contributing

Bug reports, hand-history samples, rule updates and code are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md); security issues go through [SECURITY.md](SECURITY.md). A room changed its rules? Open an issue with a link to the room's own page: that is the most useful report this project can get.

<a id="licence"></a>
## Licence and disclaimers

Tableread is released under the [MIT License](LICENSE).

Tableread is an independent project. It is **not affiliated with PokerStars, GGPoker or any poker room**; room and product names (PokerStars, GGPoker, CoinPoker, WPT Global, partypoker, Winamax, iPoker, 888poker, ACR, PokerTracker, Hold'em Manager, Hand2Note, DriveHUD) belong to their owners and are used here only to describe rules and compatibility. Screen names in the screenshots are invented, and the table in them is drawn for this project, not taken from any poker client.

Room rules in this README describe what could be found at time of writing (late 2026). They are not legal advice and not a guarantee. You are responsible for following the rules of the room you play on.

<a id="responsible-play"></a>
## Play responsibly

Tableread is for adults (18+, or the legal age where you live). Online poker for real money is restricted or illegal in some countries; this tool is for study and for use where playing is legal. Play within limits you set before you sit down. If poker stops being fun, help is free and confidential: [BeGambleAware](https://www.begambleaware.org) · [GamCare](https://www.gamcare.org.uk) · 1-800-GAMBLER (US).

---

<div align="center">

If Tableread made a table easier to read, a ⭐ on the repo helps other players find it.

<sub>Keywords: free poker HUD · poker HUD overlay · pot odds overlay · opponent stats · VPIP PFR 3-bet · open source poker HUD for Windows, macOS and Linux · free alternative to PokerTracker 4 HUD and Hold'em Manager 3 HUD · poker HUD for Mac · poker HUD for Linux</sub>

</div>

---

Reviewed with [Claude](https://claude.ai) — the AI assistant from Anthropic.
