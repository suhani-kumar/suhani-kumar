"""Draws the profile artwork. Standard library only: python3 scripts/build_art.py"""
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
random.seed(11)

GLYPHS = {
    "s": ["01111", "11000", "11000", "01110", "00011", "00011", "11110"],
    "u": ["11011", "11011", "11011", "11011", "11011", "11011", "01110"],
    "h": ["11000", "11000", "11110", "11011", "11011", "11011", "11011"],
    "a": ["01110", "11011", "11011", "11111", "11011", "11011", "11011"],
    "n": ["11110", "11011", "11011", "11011", "11011", "11011", "11011"],
    "i": ["11", "11", "00", "11", "11", "11", "11"],
    "k": ["11011", "11011", "11110", "11100", "11110", "11011", "11011"],
    "m": ["1101110", "1111111", "1101011", "1101011", "1101011", "1101011", "1101011"],
    "r": ["11110", "11011", "11011", "11110", "11110", "11011", "11011"],
}
ROWS = ["#FF4F9A", "#FF6B6B", "#FF8F3F", "#FFB800", "#FFE066", "#8CF0C8", "#54D6FF"]
SANS = "font-family=\"'Avenir Next','Segoe UI',Ubuntu,Helvetica,Arial,sans-serif\""
MONO = "font-family=\"ui-monospace,SFMono-Regular,Menlo,Consolas,monospace\""
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def word(text):
    """(column, row) of every filled cell, plus the word's width."""
    cells, x = [], 0
    for ch in text:
        g = GLYPHS[ch]
        cells += [(x + c, r) for r, line in enumerate(g) for c, v in enumerate(line) if v == "1"]
        x += len(g[0]) + 1
    return cells, x - 1


def banner():
    W, H, P = 1200, 440, 20
    cols, rows = W // P, H // P
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="suhani kumar">',
        "<style>"
        ".c{animation:sort 1.5s cubic-bezier(.2,.9,.25,1.08) backwards,glint 7s ease-in-out infinite}"
        "@keyframes sort{0%{transform:translate(var(--x),var(--y));fill:var(--f)}"
        "35%{transform:translate(var(--x),0);fill:var(--f)}100%{transform:none}}"
        "@keyframes glint{0%,8%,100%{fill-opacity:1}4%{fill-opacity:.45}}"
        + STILL + "</style>",
        f'<clipPath id="r"><rect width="{W}" height="{H}" rx="24"/></clipPath><g clip-path="url(#r)">',
        f'<rect width="{W}" height="{H}" fill="#2431D8"/>',
    ]
    for r in range(rows):
        for c in range(cols):
            shade = random.choice(["#2C3AE4", "#2C3AE4", "#2936DD", "#3546F0"])
            out.append(f'<rect x="{c*P+2}" y="{r*P+2}" width="16" height="16" rx="4" fill="{shade}"/>')
    for text, top in (("suhani", 3), ("kumar", 12)):
        cells, width = word(text)
        left = (cols - width) // 2
        for c, r in cells:
            col, row = left + c, top + r
            dx = (random.randrange(cols) - col) * P
            dy = (random.randrange(rows) - row) * P
            wait = 0.25 + r * 0.13 + random.random() * 0.25 + (0.35 if top > 5 else 0)
            glint = 3.5 + (col + row) * 0.035
            out.append(
                f'<rect class="c" x="{col*P+1}" y="{row*P+1}" width="18" height="18" rx="4" fill="{ROWS[r]}" '
                f'style="--x:{dx}px;--y:{dy}px;--f:{random.choice(ROWS)};animation-delay:{wait:.2f}s,{glint:.2f}s"/>'
            )
    out.append("</g></svg>")
    (OUT / "banner.svg").write_text("\n".join(out))


def sql_poster():
    s = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400" role="img" aria-label="A DELETE statement with no WHERE clause gets flagged as high severity">
<style>
.scan{{animation:scan 6s ease-in-out infinite}}
.hit{{animation:hit 6s ease-out infinite;transform-origin:424px 262px}}
@keyframes scan{{0%{{transform:translateY(0);opacity:0}}6%{{opacity:1}}34%{{transform:translateY(250px);opacity:1}}40%,100%{{transform:translateY(250px);opacity:0}}}}
@keyframes hit{{0%,34%{{opacity:0;transform:scale(1.7) rotate(-14deg)}}40%,94%{{opacity:1;transform:rotate(-7deg)}}100%{{opacity:0;transform:rotate(-7deg)}}}}
.hit{{transform:rotate(-7deg)}}
{STILL}
</style>
<rect width="600" height="400" rx="24" fill="#FF4F9A"/>
<rect x="36" y="44" width="528" height="312" rx="14" fill="#2A0A3D"/>
<g {MONO} font-size="23" fill="#FFD9EA">
<text x="64" y="102"><tspan fill="#54D6FF">def</tspan> purge_staging(cursor):</text>
<text x="64" y="142" xml:space="preserve">    cursor.execute(</text>
<text x="64" y="182" xml:space="preserve" fill="#FFE066">      "DELETE FROM staging_orders"</text>
<text x="64" y="222" xml:space="preserve">    )</text>
</g>
<rect class="scan" x="36" y="62" width="528" height="5" fill="#8CF0C8" opacity="0"/>
<g class="hit"><rect x="298" y="222" width="252" height="80" rx="10" fill="#FFB800"/>
<text x="424" y="273" text-anchor="middle" {SANS} font-size="31" font-weight="800" fill="#2A0A3D">No WHERE!</text></g>
</svg>'''
    (OUT / "sql-review.svg").write_text(s)


def kotahi_poster():
    items = ["Title", "Abstract", "DOI", "Co-authors"]
    rows = []
    for i, label in enumerate(items):
        y, start = 104 + i * 48, 8 + i * 11
        rows.append(f'''<style>.t{i}{{animation:t{i} 7s ease-out infinite}}@keyframes t{i}{{0%,{start}%{{stroke-dashoffset:40}}{start+6}%,94%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:40}}}}</style>
<rect x="92" y="{y-23}" width="30" height="30" rx="8" fill="#E6F1E1"/>
<path class="t{i}" d="M99 {y-8}l6 7 12-14" fill="none" stroke="#2B5F1C" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="40"/>
<text x="140" y="{y+1}" font-size="25" font-weight="600" fill="#17330F">{label}</text>''')
    s = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400" role="img" aria-label="A submission checklist ticks itself off until the paper is ready to submit">
<style>.go{{animation:go 7s ease-out infinite;transform-origin:300px 316px}}
@keyframes go{{0%,50%{{opacity:.3;transform:none}}56%{{opacity:1;transform:scale(1.06)}}61%,94%{{opacity:1;transform:none}}100%{{opacity:.3}}}}
{STILL}</style>
<rect width="600" height="400" rx="24" fill="#8CF0C8"/>
<rect x="60" y="44" width="480" height="312" rx="14" fill="#fff"/>
<g {SANS}>{"".join(rows)}
<g class="go"><rect x="92" y="286" width="416" height="52" rx="10" fill="#2B5F1C"/>
<text x="300" y="320" text-anchor="middle" font-size="24" font-weight="700" fill="#fff">Ready to submit</text></g></g>
</svg>'''
    (OUT / "kotahi.svg").write_text(s)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    banner(); sql_poster(); kotahi_poster()
