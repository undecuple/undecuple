#!/usr/bin/env python3
"""Rebuild the repository's image assets from fixed inputs (standard library only, no network, no randomness).

    python3 tools/make_assets.py [OUTDIR]     writes banner.svg (animated) and divider.svg (default: assets/)

A rerun gives the same bytes. The SVGs are written as text.
"""
import os
import sys

BG, FRAME, FG, SH = "#101113", "#554a62", "#9f9e99", "#554a62"
ACCENT, MID, GLOW = "#997e95", "#997e95", "#e1ffe5"
CELL, ADV, X0, Y0 = 11, 66, 44, 46
WORD = ["#...#|#...#|#...#|#...#|.###.", "####.|#...#|#...#|#...#|#...#", "####.|#...#|#...#|#...#|####.",
        "#####|#....|####.|#....|#####", ".####|#....|#....|#....|.####", "#...#|#...#|#...#|#...#|.###.",
        "####.|#...#|####.|#....|#....", "#....|#....|#....|#....|#####", "#####|#....|####.|#....|#####"]  # "undecuple"


def cells():
    out = []
    for i, g in enumerate(WORD):
        for r, row in enumerate(g.split("|")):
            for c, ch in enumerate(row):
                if ch == "#":
                    out.append((X0 + i * ADV + c * CELL, Y0 + r * CELL))
    return out


def path(cs, dx=0, dy=0):
    return "".join(f"M{x + dx} {y + dy}h11v11h-11z" for x, y in cs)


DITHER = ('<pattern id="%s" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="2" height="2" fill="#554a62"/>'
          '<rect x="2" y="2" width="2" height="2" fill="#554a62"/></pattern>')


STYLE = """<style>
.glint, .cursor { opacity: 0; }
@media (prefers-reduced-motion: no-preference) {
  .glint { opacity: 1; animation: sweep 7s ease-in-out infinite; }
  .cursor { animation: blink 1.1s steps(1, end) infinite; }
  .shadow { animation: drift 7s ease-in-out infinite; }
}
@keyframes sweep { 0% { transform: translateX(-140px); } 45% { transform: translateX(700px); } 100% { transform: translateX(700px); } }
@keyframes blink { 0%, 100% { opacity: 1; } 50% { opacity: 0; } }
@keyframes drift { 0%, 100% { opacity: 1; } 50% { opacity: 0.55; } }
</style>"""


def banner_svg():
    cs = cells()
    return "\n".join([
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 671 158" width="1342" height="316" role="img" aria-labelledby="t">',
        '<title id="t">undecuple</title>',
        '<defs>',
        DITHER % "dither",
        '<linearGradient id="glint" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e1ffe5" stop-opacity="0"/>'
        '<stop offset="0.5" stop-color="#e1ffe5" stop-opacity="0.85"/><stop offset="1" stop-color="#e1ffe5" stop-opacity="0"/></linearGradient>',
        f'<clipPath id="letters"><path d="{path(cs)}"/></clipPath>',
        STYLE,
        '</defs>',
        f'<rect width="671" height="158" fill="{BG}"/>',
        f'<rect x="3" y="3" width="665" height="152" fill="none" stroke="{FRAME}" stroke-width="2"/>',
        f'<rect x="8" y="8" width="655" height="142" fill="none" stroke="{FRAME}" stroke-width="2"/>',
        f'<path class="shadow" d="{path(cs, 11, 11)}" fill="url(#dither)" shape-rendering="crispEdges"/>',
        f'<path d="{path(cs)}" fill="{FG}" shape-rendering="crispEdges"/>',
        '<g clip-path="url(#letters)"><rect class="glint" x="0" y="40" width="140" height="70" fill="url(#glint)"/></g>',
        '<rect class="cursor" x="648" y="90" width="9" height="11" fill="#a7d8b0" shape-rendering="crispEdges"/>',
        '</svg>', ''])


def divider_svg():
    rows = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 16" width="1320" height="32" role="img" aria-label="divider">',
        f'<rect width="660" height="16" fill="{BG}"/>',
        '<defs>' + DITHER % "d" + '</defs>']
    for x in (6, 378):
        rows += [f'<rect x="{x}" y="4" width="276" height="2" fill="{FRAME}"/>',
                 f'<rect x="{x}" y="10" width="276" height="2" fill="{FRAME}"/>',
                 f'<rect x="{x}" y="6" width="276" height="4" fill="url(#d)"/>']
    for x, col, op in ((302, ACCENT, "0.25"), (310, ACCENT, "0.5"), (318, ACCENT, "0.75"), (326, GLOW, "1"),
                       (334, ACCENT, "0.75"), (342, ACCENT, "0.5"), (350, ACCENT, "0.25")):
        rows.append(f'<rect x="{x}" y="4" width="8" height="8" fill="{col}" fill-opacity="{op}"/>')
    rows += ['</svg>', '']
    return "\n".join(rows)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "assets"
    os.makedirs(out, exist_ok=True)
    for name, data in (("banner.svg", banner_svg().encode()), ("divider.svg", divider_svg().encode())):
        with open(os.path.join(out, name), "wb") as f:
            f.write(data)
        print(name, len(data))


if __name__ == "__main__":
    main()
