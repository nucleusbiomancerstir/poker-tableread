# Changelog

All notable changes to Tableread are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

## 1.6.5 — 10 December 2026

A maintenance release.

### Fixes

- Table scan keeps window positions on monitor changes
- Player notes handle 10k-hand pools

## 1.6.4 — 09 December 2026

A maintenance release.

### Fixes

- Table scan handles rooms with renamed tables mid-session
- Player notes open instantly on large pools

## 1.6.3 — 07 December 2026

A maintenance release.

### Fixes

- Table scan keeps window positions after a monitor change
- Player notes open instantly on 10k-hand pools

## 1.6.2 — 06 December 2026

A maintenance release.

### Fixes

- Table scan handles rooms that rename their tables mid-session
- Player notes survive a database compact

## 1.6.1 — 05 December 2026

A maintenance release.

### Fixes

- Player pool notes keep manual edits after a refresh
- Table scan window stays on top in fullscreen

## [1.6.0] - 2026-12-02

### Added
- Stat box can show four stats at once with the fourth slot configurable
- Pot odds panel gets the effective stack behind, not only the pot

### Fixed
- Hand history import from GGPoker folders with non-ASCII characters

## [1.5.0] - 2026-11-29

### Added
- Stat box can show four stats at once with the fourth slot configurable
- Pot odds panel gets the effective stack behind, not only the pot

### Fixed
- Hand history import from GGPoker folders with non-ASCII characters

**Windows 10/11, macOS, Linux. MIT license.**

## [1.0.0] - 2026-11-27

### Added
- Live screen: a stat box under each opponent (VPIP / PFR / 3-bet, then AF, a standout stat and the hand count) with a tag in the corner and a cyan border on the opponent in the hand.
- Opponent panel: the three main numbers, went to showdown, fold to c-bet, turn bet and check-raise as bars, each with a tick for the pool average from your own database.
- Pot odds panel: ratio, the call and what it wins, equity needed, outs and the chance to hit; a bet-size reference table where a room writes the hand only after it ends.
- Player page: three large numbers against the pool, a plain-words description of past play, notes, and the tags FISH, REG, NIT, LAG and WHALE (set automatically after 100 hands, or by hand).
- Stat box editor: six slots, a tray of twelve more stats, a preview at actual size, sample-size dimming under 100 hands.
- Room rules: a built-in dated list with Allowed, Check and Paused, a weekly check for a newer list, and a pause with a Quit button when a room that bans HUDs is in front.
- Import: hand-history folders for the iPoker network, Winamax and 888poker, import on start and while you play.
- Settings: overlay opacity, text size, a hide hotkey (Ctrl+Shift+H), database folder, backup, update check.
- Windows installer and portable zip, macOS universal DMG, Linux AppImage and .deb.

### Notes
- Room rules reflect what could be found on 27 November 2026 and are listed with their sources in the design notes. Check the room's own rules before you play.

[Unreleased]: https://github.com/nucleusbiomancerstir/poker-tableread/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/nucleusbiomancerstir/poker-tableread/releases/tag/v1.0.0
