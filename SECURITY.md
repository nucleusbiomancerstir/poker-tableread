# Security policy

## Supported versions
Only the latest release of Tableread receives security fixes. The app can check for a new version on start (you can turn this off in Settings).

## Reporting a vulnerability
Please **do not** open a public issue. Report privately through
[GitHub Security Advisories](https://github.com/nucleusbiomancerstir/poker-tableread/security/advisories/new).
Include the version, the operating system, steps to reproduce and, if possible, a sample file that triggers the problem (with screen names removed).
We aim to reply within 72 hours and to ship a fix for confirmed issues within 14 days.

## Scope
Tableread parses files written by other programs and draws a window over them, so these areas matter most:
- Crafted hand-history files that crash the parser, corrupt the database or write outside the database folder.
- The room-rules list download: anything that could make Tableread accept a tampered list, for example one that marks a room that bans HUDs as Allowed.
- The updater: anything that could install an unsigned or tampered build.
- The overlay window and the hide hotkey: input that should reach the poker client being captured, or the reverse.
- The Accessibility permission on macOS being used for anything other than following a table window's position.

## What Tableread does not do
It has no account system, sends no telemetry and uploads no hands, notes or statistics. It does not capture the poker client's screen, read its memory or send it input. The only network requests are the optional check for a new version and for a newer rules list, and both only download.
