# /// script
# requires-python = ">=3.11"
# dependencies = ["fonttools[woff]==4.60.1"]
# ///
"""header.py: draws profile/header-light.svg and header-dark.svg.

    uv run tools/header.py <folder with recursive.woff2>

An SVG in a README can't load a font, so every letter here is an outline. The film plays once
and rests on the first change. If the reader asked for less motion, it doesn't play at all.

The man in the margin is called Nobody. Type <:> and tilt your head.
"""
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

FONTS = Path(sys.argv[1])
OUT = Path(__file__).parent.parent / "profile"

# What people say, and what does the work. [ ] is where the marker goes.
CHANGES = [
    ("make the jump feel fair", "add 100 ms of [coyote time] at the ledge"),
    ("make it look fast", "[pan] with the rider at 1/30 second"),
    ("the trees look fake", "spread them evenly, but [not like an orchard]"),
    ("use lots of nice animation", "only the front moves. [the far end stays put]"),
]
W, H, SIGN, LEFT, RULE = 720, 164, 84, 112, 45  # RULE is the margin line
SIZE, BEFORE, AFTER = 25, 66, 116  # letter size, and the two baselines
PX = 2  # one pixel of him
HOLD, FADE = 4.2, 0.25  # seconds
TOTAL = HOLD * len(CHANGES)

# Green cloth by day. By night the lights are out and the letters glow.
THEMES = {
    "light": dict(cloth="#2fb573", ink="#07130d", mark="#ffe04a", on="#0f1512"),
    "dark": dict(cloth="#0d3d2a", ink="#6fe3a5", mark="#ffe04a", on="#0f1512"),
}
HAT = "M9 0h3v1h-3zM7 1h4v1h-4zM12 1h1v1h-1zM6 2h4v1h-4zM5 3h6v1h-6zM4 4h8v1h-8zM1 5h14v1h-14zM1 10h14v1h-14zM4 11h8v1h-8zM5 12h6v1h-6zM6 13h4v1h-4zM3 14h1v1h-1zM5 14h4v1h-4zM4 15h3v1h-3z"


class Face:
    def __init__(self, file, name, **axes):
        self.font = instantiateVariableFont(TTFont(FONTS / file), axes)
        self.cmap, self.glyphs, self.name = self.font.getBestCmap(), self.font.getGlyphSet(), name
        self.scale, self.used = SIZE / self.font["head"].unitsPerEm, {}

    def set(self, text, x):
        """The letters as <use>, and where the next one would go."""
        out = []
        for ch in text:
            glyph = self.cmap[ord(ch)]
            if ch != " ":
                pen = SVGPathPen(self.glyphs, ntos=lambda n: f"{n:.0f}")
                self.glyphs[glyph].draw(pen)
                self.used[glyph] = pen.getCommands()
                out.append(f'<use href="#{self.name}{glyph}" x="{x / self.scale:.0f}"/>')
            x += self.glyphs[glyph].width * self.scale
        return "".join(out), x


def draw(theme):
    c = THEMES[theme]
    plain, bold = Face("recursive.woff2", "p", wght=480, MONO=0, CASL=1), Face("recursive.woff2", "b", wght=780, MONO=0, CASL=1)
    mono = Face("recursive.woff2", "m", wght=800, MONO=1, CASL=1)
    line = lambda y, letters, fill: f'<g transform="translate(0 {y}) scale({plain.scale:.5f} -{plain.scale:.5f})" fill="{fill}">{letters}</g>'
    mline = lambda y, letters, fill: f'<g transform="translate(0 {y}) scale({mono.scale:.5f} -{mono.scale:.5f})" fill="{fill}">{letters}</g>'
    body, css = [], []
    for i, (said, does) in enumerate(CHANGES):
        said_letters, said_end = plain.set(said, LEFT)
        head, rest = does.split("[")
        marked, tail = rest.split("]")
        a, x0 = bold.set(head, LEFT)
        b, x1 = bold.set(marked, x0)
        d, _ = bold.set(tail, x1)
        minus, plus = mono.set("-", SIGN)[0], mono.set("+", SIGN)[0]
        body.append(
            f'<g class="s s{i}"><g opacity=".72">{mline(BEFORE, minus, c["ink"])}{line(BEFORE, said_letters, c["ink"])}'
            f'<path class="k" d="M{LEFT - 2} {BEFORE - 9}H{said_end + 2:.0f}" stroke="{c["ink"]}" stroke-width="2" pathLength="1"/></g>'
            f'<g class="a">{mline(AFTER, plus, c["ink"])}'
            f'<rect class="m" x="{x0 - 5:.0f}" y="{AFTER - 24}" width="{x1 - x0 + 10:.0f}" height="33" fill="{c["mark"]}"/>'
            f'{line(AFTER, a + d, c["ink"])}{line(AFTER, b, c["on"])}</g></g>'
        )
        # Each change gets its turn. The first is shown from the start and comes back at the end.
        pc = lambda t: f"{100 * t / TOTAL:.2f}%"
        t0, t1 = i * HOLD, (i + 1) * HOLD
        if i == 0:
            css.append(f"@keyframes s0{{0%,{pc(t1 - FADE)}{{opacity:1}}{pc(t1)},{pc(TOTAL - FADE)}{{opacity:0}}100%{{opacity:1}}}}")
        else:
            css.append(f"@keyframes s{i}{{0%,{pc(t0)}{{opacity:0}}{pc(t0 + FADE)},{pc(t1 - FADE)}{{opacity:1}}{pc(t1)},100%{{opacity:0}}}}")
        css.append(f".s{i}{{animation:s{i} {TOTAL}s linear both}}")
        for part, at in (("k", 0.9), ("a", 1.3), ("m", 1.75)):
            css.append(f".s{i} .{part}{{animation-delay:{t0 + at:.2f}s}}")
    # He is the cursor: on the line that goes, then on the line that works. He walks in steps.
    pc = lambda t: f"{100 * t / TOTAL:.2f}%"
    walk = [f"{pc(i * HOLD + at)}{{transform:translateY({y}px)}}" for i in range(len(CHANGES)) for at, y in ((0, 0), (1.05, 0), (1.35, AFTER - BEFORE), (HOLD - 0.01, AFTER - BEFORE))]
    css.append(f"@keyframes w{{{''.join(walk)}100%{{transform:translateY({AFTER - BEFORE}px)}}}}.w{{animation:w {TOTAL}s steps(4) both}}")
    him = (
        f'<path d="M{RULE} 0V{H}" stroke="{c["ink"]}" stroke-opacity=".3" stroke-width="2"/>'
        f'<g class="w"><g transform="translate({RULE - 8 * PX} {BEFORE - 9 - 8 * PX}) scale({PX})" shape-rendering="crispEdges">'
        f'<path d="M0 7h16v2H0z" fill="{c["cloth"]}"/><path d="{HAT}" fill="{c["ink"]}"/><path class="e" d="M5 7h2v2H5zM9 7h2v2H9z" fill="#fff"/></g></g>'
    )
    css.append("@keyframes e{0%,97%{opacity:1}98%,100%{opacity:0}}.e{animation:e 4.7s step-end 3}")
    glyphs = "".join(f'<path id="{f.name}{g}" d="{d}"/>' for f in (plain, bold, mono) for g, d in sorted(f.used.items()))
    alt = " ".join(f"Before: {s}. After: {d.replace('[', '').replace(']', '')}." for s, d in CHANGES)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{alt}">'
        f"<title>{alt}</title><style>.s{{opacity:0}}.s0{{opacity:1}}.k{{fill:none}}.w{{transform:translateY({AFTER - BEFORE}px)}}.m{{transform-box:fill-box;transform-origin:0 50%}}"
        "@media(prefers-reduced-motion:no-preference){"
        ".k{stroke-dasharray:1;animation:k .3s ease-out both}.a{animation:a .25s ease-out both}.m{animation:m .45s cubic-bezier(.33,.9,.2,1) both}"
        "@keyframes k{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes a{from{opacity:0;transform:translateY(-6px)}}@keyframes m{from{transform:scaleX(0)}}"
        f'{"".join(css)}}}</style><defs>{glyphs}</defs><path d="M0 0H{W}V{H}H0z" fill="{c["cloth"]}"/>{him}{"".join(body)}</svg>\n'
    )


for theme in THEMES:
    file = OUT / f"header-{theme}.svg"
    file.write_text(draw(theme))
    print(file.name, f"{file.stat().st_size / 1000:.0f} KB")
