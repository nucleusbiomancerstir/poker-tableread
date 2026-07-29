"""Tableread README hero: one drawing, two outputs.

  python design/marketing/gen_banner.py

writes
  design/marketing/banner.html   the drawing inline in a page, Apple families first (source of assets/banner.png)
  assets/banner.svg              the same drawing for the README: CSS keyframes only, no scripts, system font stack

The stat boxes use condensed numerals. A system font has no condensed width, so every condensed text in banner.svg
carries textLength (the width it has in the mock-up render) and the glyphs are squeezed to fit. The widths live in
banner-fit.json; when the mock-up fonts are present on this machine they are measured again on every run.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
FIT_FILE = HERE / "banner-fit.json"

HTML_FONT = ("'SF Pro','SF Pro Display','SF Pro Text',-apple-system,BlinkMacSystemFont,"
             "'Segoe UI Variable','Segoe UI',system-ui,sans-serif")
SVG_FONT = "-apple-system,BlinkMacSystemFont,'SF Pro Display','Segoe UI',Inter,'Helvetica Neue',Arial,sans-serif"

BG, PANEL, PANEL2, LINE = "#08090b", "#0f1114", "#15181c", "#22262c"
TEXT, TEXT2, TEXT3, ACC = "#eef1f4", "#a2a9b2", "#646b74", "#46e8ff"
FELT, FELT_LINE, RAIL = "#163430", "#24504a", "#0c0e10"
SUITS = {"s": "#15171a", "h": "#e5484d", "d": "#3e8bff", "c": "#2fb36d"}

DUR = 10  # seconds, one loop

CSS = f"""
    text{{font-family:FONT}}
    .n{{font-stretch:72%}} .w{{font-stretch:80%}}
    .a{{animation-duration:{DUR}s;animation-iteration-count:infinite;animation-timing-function:ease-out}}
    .turn{{animation-name:turn}}@keyframes turn{{0%,18%{{opacity:0;transform:translateY(-10px)}}22%,92%{{opacity:1;transform:translateY(0)}}96%,100%{{opacity:0;transform:translateY(0)}}}}
    .bet{{animation-name:bet}}@keyframes bet{{0%,35%{{opacity:0}}38%,92%{{opacity:1}}96%,100%{{opacity:0}}}}
    .on{{animation-name:on}}@keyframes on{{0%,39%{{opacity:0}}42%,92%{{opacity:1}}96%,100%{{opacity:0}}}}
    .off{{animation-name:off}}@keyframes off{{0%,39%{{opacity:1}}42%,92%{{opacity:0}}96%,100%{{opacity:1}}}}
    .s1{{animation-name:s1;animation-timing-function:step-end}}@keyframes s1{{0%{{opacity:1}}20%{{opacity:0}}94%,100%{{opacity:1}}}}
    .s2{{animation-name:s2;animation-timing-function:step-end}}@keyframes s2{{0%{{opacity:0}}20%{{opacity:1}}94%,100%{{opacity:0}}}}
"""
# outs: lit on the flop, recounted one by one when the turn card lands
for i in range(9):
    a = 22 + i * 1.3
    CSS += (f"    .o{i}{{animation-name:o{i};animation-timing-function:step-end}}"
            f"@keyframes o{i}{{0%{{fill:{ACC}}}20%{{fill:#2a3036}}{a:.1f}%,100%{{fill:{ACC}}}}}\n")


def build(svg: bool, fit: dict) -> str:
    font = SVG_FONT if svg else HTML_FONT
    out = []

    def T(x, y, s, size, fill=TEXT, weight=400, anchor=None, cls="", key=None, extra=""):
        a = f' text-anchor="{anchor}"' if anchor else ""
        c = f' class="{cls}"' if cls else ""
        f = ""
        if key:
            if svg and key in fit:
                # textLength counts the dx shifts of the tspans, the measured glyph run does not
                shifts = sum(float(v) for v in re.findall(r'dx="([\d.]+)"', s))
                f = f' textLength="{round(fit[key] + shifts, 1)}" lengthAdjust="spacingAndGlyphs"'
            elif not svg:
                f = f' data-fit="{key}"'
        return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}"{a}{c}{f}{extra}>{s}</text>'

    def card(x, y, rank, suit, w=50, h=69):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5.5" fill="#f4f4f1"/>'
                + T(x + 7, y + 26, rank, 25, SUITS[suit], 800, cls="w", key=f"r{rank}")
                + f'<use href="#su-{suit}" x="{x + 5}" y="{y + 31}" width="21" height="21" fill="{SUITS[suit]}"/>')

    o = out.append
    o(f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="400" viewBox="0 0 1280 400" role="img" aria-labelledby="t d">')
    o('  <title id="t">Tableread: free poker HUD with opponent stats and pot odds</title>')
    o('  <desc id="d">A stat box under an opponent shows VPIP 41, PFR 8 and 3-bet 2. The turn card lands, the opponent bets $6.25 into $18.75 and the pot odds panel shows 4.0 to 1, 20.0% equity needed, 9 outs.</desc>')
    o("  <style>" + CSS.replace("FONT", font) + "  </style>")
    o("""  <defs>
    <clipPath id="win"><rect x="624" y="40" width="592" height="320" rx="10"/></clipPath>
    <symbol id="su-s" viewBox="0 0 24 24"><path d="M12 2c2.9 3.9 8.5 6.9 8.5 11.6 0 2.5-1.9 4.3-4.2 4.3-1.4 0-2.5-.6-3.3-1.6.1 2.2.9 3.9 2.4 5.2H8.6c1.5-1.3 2.3-3 2.4-5.2-.8 1-1.9 1.6-3.3 1.6-2.3 0-4.2-1.8-4.2-4.3C3.5 8.9 9.1 5.9 12 2z"/></symbol>
    <symbol id="su-h" viewBox="0 0 24 24"><path d="M12 21.5C5.6 16.6 2.6 12.9 2.6 8.9c0-3.1 2.4-5.4 5.2-5.4 1.7 0 3.2.8 4.2 2.2 1-1.4 2.5-2.2 4.2-2.2 2.8 0 5.2 2.3 5.2 5.4 0 4-3 7.7-9.4 12.6z"/></symbol>
    <symbol id="su-c" viewBox="0 0 24 24"><path d="M12 2.2a4.5 4.5 0 0 1 3.9 6.8 4.5 4.5 0 1 1-2.9 7.7c.2 1.9.9 3.5 2.2 4.8H8.8c1.3-1.3 2-2.9 2.2-4.8A4.5 4.5 0 1 1 8.1 9 4.5 4.5 0 0 1 12 2.2z"/></symbol>
  </defs>""")
    o(f'  <rect width="1280" height="400" fill="{BG}"/>')

    # ---------- left: name and claim ----------
    o(f'  <rect x="65.1" y="45.1" width="23.8" height="23.8" rx="5.4" fill="none" stroke="{ACC}" stroke-width="2.2"/>')
    o(f'  <rect x="72.5" y="52.5" width="9" height="9" rx="1.2" fill="{ACC}"/>')
    o("  " + T(102, 64, "Tableread", 20, TEXT, 700))
    o("  " + T(64, 138, "FREE POKER HUD FOR WINDOWS, MACOS AND LINUX", 12, TEXT3, 600, extra=' letter-spacing="1.1"'))
    o("  " + T(63, 192, "Opponent stats", 50, TEXT, 700))
    o("  " + T(63, 248, "and pot odds.", 50, TEXT, 700))
    o("  " + T(64, 294, "Over your table, built only from your own hand", 17, TEXT2))
    o("  " + T(64, 320, "histories. Pauses itself where HUDs are banned.", 17, TEXT2))
    o(f'  <rect x="64" y="347" width="8" height="8" rx="2" fill="{ACC}"/>')
    o("  " + T(82, 356, "Free and open source. No account, data stays on your PC.", 13.5, TEXT3))

    # ---------- right: a crop of the live screen ----------
    cx = 784  # centre of the table crop
    o(f'  <rect x="624" y="40" width="592" height="320" rx="10" fill="#0b0d0f"/>')
    o('  <g clip-path="url(#win)">')
    o(f'    <rect x="{cx - 216}" y="138" width="432" height="420" rx="210" fill="{RAIL}" stroke="#1b1f23"/>')
    o(f'    <rect x="{cx - 198}" y="156" width="396" height="384" rx="192" fill="{FELT}" stroke="{FELT_LINE}" stroke-width="2"/>')
    # opponent seat: hole-card backs, name plate, stat box
    for bx in (cx - 39, cx + 2):
        o(f'    <rect x="{bx}" y="54" width="37" height="52" rx="5" fill="#1d232a" stroke="#39424c"/>'
          f'<rect x="{bx + 5}" y="59" width="27" height="42" rx="2.5" fill="none" stroke="#39424c"/>')
    px, pw = cx - 86, 172
    o(f'    <path d="M{px} 150V105a9 9 0 0 1 9-9h{pw - 18}a9 9 0 0 1 9 9v45z" fill="#121518" stroke="{ACC}"/>')
    o(f'    <path d="M{px} 150h{pw}v49a7 7 0 0 1-7 7h-{pw - 14}a7 7 0 0 1-7-7z" fill="#060709" fill-opacity=".88" stroke="{ACC}"/>')
    o("    " + T(cx, 119, "Fjord_44", 16, "#dfe4e8", 600, "middle"))
    o("    " + T(cx, 139, "$47.05", 15.5, TEXT2, 400, "middle"))
    slash = f'<tspan dx="8.6" fill="{TEXT3}" font-weight="500">/</tspan>'
    o("    " + T(px + 10, 174, f'41{slash}<tspan dx="8.6">8</tspan>{slash}<tspan dx="8.6">2</tspan>', 15.5, TEXT, 700, cls="n", key="l1"))
    o("    " + T(px + pw - 9, 173, "FISH", 13.5, ACC, 700, "end", cls="n", key="tag", extra=' letter-spacing=".5"'))
    o("    " + T(px + 10, 194, 'AF 1.1<tspan dx="8.6">WTSD 37</tspan><tspan dx="8.6">612</tspan>', 15.5, TEXT2, 400, cls="n", key="l2"))
    # bet, pot, board
    o(f'    <g class="a bet"><circle cx="{cx + 84}" cy="230" r="6.3" fill="#e9ecef" stroke="#9aa3ab" stroke-width="3.6"/>'
      + T(cx + 99, 235.5, "$6.25", 15.5, "#dfe9e6", 600, cls="n", key="bet") + "</g>")
    o(f'    <circle cx="{cx - 52}" cy="250" r="6.3" fill="#e9ecef" stroke="#9aa3ab" stroke-width="3.6"/>')
    o("    " + T(cx - 37, 255.5, "Pot $18.75", 16, "#d9e6e3", 600, cls="n", key="pot"))
    bx0 = cx - 112
    o("    " + card(bx0, 270, "K", "s") + card(bx0 + 58, 270, "9", "h") + card(bx0 + 116, 270, "4", "h"))
    o('    <g class="a turn">' + card(bx0 + 174, 270, "2", "c") + "</g>")
    # side panel
    o(f'    <rect x="944" y="40" width="272" height="320" fill="{PANEL}"/>')
    o(f'    <path d="M944.5 40v320M944 204.5h272" stroke="{LINE}"/>')
    L, R = 966, 1194
    o("    " + T(L, 74, "OPPONENT IN HAND", 11, TEXT3, 600, extra=' letter-spacing="1"'))
    o("    " + T(R, 74, "612 hands", 11.5, TEXT3, 500, "end"))
    o("    " + T(L, 107, "Fjord_44", 22, TEXT, 700))
    o("    " + T(R, 106, "Loose · passive", 13, ACC, 600, "end"))
    o(f'    <rect x="{L}.5" y="124.5" width="{R - L - 1}" height="58" rx="6" fill="{PANEL2}" stroke="{LINE}"/>')
    o(f'    <path d="M{L + 76}.5 125v57M{L + 152}.5 125v57" stroke="{LINE}"/>')
    for i, (k, v) in enumerate((("VPIP", "41"), ("PFR", "8"), ("3-bet", "2"))):
        o("    " + T(L + 11 + i * 76, 143, k, 11.5, TEXT3, 400, cls="n", key="k" + k)
          + T(L + 11 + i * 76, 171, v, 26, TEXT, 700, cls="w", key="v" + v))
    o("    " + T(L, 234, "POT ODDS", 11, TEXT3, 600, extra=' letter-spacing="1"'))
    o('    <g class="a s1">' + T(R, 234, "flop", 11.5, TEXT3, 500, "end") + "</g>")
    o('    <g class="a s2">' + T(R, 234, "turn", 11.5, TEXT3, 500, "end") + "</g>")
    o('    <g class="a off">' + T(L, 281, "–", 40, TEXT3, 700, cls="w") + T(R, 271, "No bet to call", 13.5, TEXT2, 400, "end", cls="n", key="nobet") + "</g>")
    o('    <g class="a on">' + T(L, 281, f'4.0<tspan dx="5" font-size="15" font-weight="500" fill="{TEXT2}">: 1</tspan>', 40, TEXT, 700, cls="w", key="big")
      + T(R, 261, "Call $6.25 to win $25.00", 13.5, TEXT2, 400, "end", cls="n", key="call")
      + T(R, 281, f'Need <tspan fill="{ACC}" font-weight="700">20.0%</tspan> equity', 13.5, TEXT2, 400, "end", cls="n", key="need") + "</g>")
    seg = (R - L - 11 * 4) / 12
    for i in range(12):
        cls = f' class="a o{i}"' if i < 9 else ""
        o(f'    <rect x="{L + i * (seg + 4):.2f}" y="298" width="{seg:.2f}" height="7" rx="1"{cls} fill="{ACC if i < 9 else "#2a3036"}"/>')
    o('    <g class="a s1">' + T(L, 328, "9 outs to the flush · 35.0% by the river", 12, TEXT3, key="cap1") + "</g>")
    o('    <g class="a s2">' + T(L, 328, "9 outs to the flush · 19.6% on the river", 12, TEXT3, key="cap2") + "</g>")
    o("  </g>")
    o(f'  <rect x="624.5" y="40.5" width="591" height="319" rx="9.5" fill="none" stroke="{LINE}"/>')
    o("</svg>")
    return "\n".join(out) + "\n"


def measure(html_path: Path):
    """Natural width of every data-fit text in the mock-up render, or None when the fonts are not on this machine."""
    try:
        sys.path.insert(0, str(HERE.parent))
        import render
        from playwright.sync_api import sync_playwright
    except Exception as e:  # playwright missing
        print("measure skipped:", e)
        return None
    render.FONTS_CSS = render.find_fonts_css(REPO)
    if not render.FONTS_CSS:
        print("measure skipped: mock-up fonts not found, keeping banner-fit.json")
        return None
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--allow-file-access-from-files"])
        page = render.new_page(b.new_context(viewport={"width": 1280, "height": 400}))
        render.prepare(page, html_path.as_uri())
        res = page.evaluate("""() => Object.fromEntries([...document.querySelectorAll('text[data-fit]')]
            .map(t => [t.dataset.fit, Math.round(t.getComputedTextLength() * 10) / 10]))""")
        b.close()
    return res


def main():
    fit = json.loads(FIT_FILE.read_text(encoding="utf-8")) if FIT_FILE.exists() else {}
    page = ("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<title>Tableread — README banner (PNG source, written by gen_banner.py)</title>\n"
            "<style>html,body{margin:0;width:1280px;height:400px;background:#08090b;overflow:hidden}svg{display:block}</style>\n"
            "</head>\n<body>\n" + build(False, fit) + "</body>\n</html>\n")
    html = HERE / "banner.html"
    html.write_text(page, encoding="utf-8", newline="\n")
    m = measure(html)
    if m:
        fit = m
        FIT_FILE.write_text(json.dumps(fit, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    out = REPO / "assets" / "banner.svg"
    out.write_text(build(True, fit), encoding="utf-8", newline="\n")
    print("wrote", html.relative_to(REPO), "and", out.relative_to(REPO), f"({len(fit)} fitted texts)")


if __name__ == "__main__":
    main()
