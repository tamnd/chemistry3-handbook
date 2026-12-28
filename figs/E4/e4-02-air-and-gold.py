"""E4, Chapter 2: the figures of the sections on the gases and on the surplus of gold."""

import math

from _e4_01 import (
    AIR,
    BACK,
    CRUST,
    FILL,
    GREY,
    IRON,
    LINE,
    MARK,
    MELT,
    ROCK,
    SHARE,
    STONE,
    arrow,
    card,
    dot,
    lead,
    left,
    page,
    planet,
    rect,
    says,
    tint,
    words,
)
from _e4_02 import CRUST_PPM, GOLD, STONE_PPM, factor
from chb.figlib import FULL, figure


@figure("e4-02-the-lost-gases", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Three pairs of columns on a scale of powers of ten, chondrite and crust in ppm. Nitrogen 1965 and 20, factor 0.0010. Carbon 37,813 and 200, factor 0.00054. Sulfur 51,800 and 260, factor 0.00052.")
def lost_gases(c):
    """E4, Chapter 2, fig:gds-lost-gases."""
    page(c, FULL, 2.8)
    x0, y0, unit = 1.6, 1.55, 0.95

    def y(v):
        return y0 + unit * math.log10(v)

    for k in range(6):
        for a, b in ([(x0, 13.3)] if k < 5 else [(x0, 9.5), (10.9, 13.3)]):    # the label 51,800 stands in the gap
            c.segment((a, y(10**k)), (b, y(10**k)), color="light", width=0.7, layer=BACK)
        words(c, x0 - 0.05, y(10**k), ["1", "10", "100", "1000", "10,000", "100,000"][k], pos="left")
    c.segment((x0, y0), (x0, y0 + 5 * unit + 0.1), width=1.0)
    c.segment((x0, y0), (13.3, y0), width=1.0)
    left(c, 0.1, 6.75, "ppm", colour="mutedtext")
    for i, (e, name) in enumerate((("N", "nitrogen"), ("C", "carbon"), ("S", "sulfur"))):
        x = 3.4 + 3.75 * i
        for dx, v, colour in ((-0.72, STONE_PPM[e], STONE), (0.72, CRUST_PPM[e], CRUST)):
            rect(c, x + dx - 0.45, y0, x + dx + 0.45, y(v), colour=colour, width=0.9, fill=tint(colour, 0.4), layer=FILL)
            words(c, x + dx, y(v) + 0.25, f"{v:,.0f}" if v >= 10000 else f"{v:.0f}")
        words(c, x, 1.2, f"{name}, factor {factor(e):.2g}" if e != "N" else f"{name}, factor {factor(e):.4f}")
    for x, colour, t in ((5.6, STONE, "chondrite"), (8.1, CRUST, "crust")):
        rect(c, x, 6.6, x + 0.35, 6.9, colour=colour, width=0.9, fill=tint(colour, 0.4), layer=FILL)
        left(c, x + 0.5, 6.75, t)
    says(c, 13.35, 0.4, "computed")


def chair(c, x, y, s=1.0, colour=CRUST, dash="solid"):
    """A chair from the side: the left end of the seat is at (x, y)."""
    for p, q in (((x, y - 0.75 * s), (x, y + 1.0 * s)), ((x, y), (x + 0.75 * s, y)), ((x + 0.75 * s, y), (x + 0.75 * s, y - 0.75 * s)), ((x, y - 0.38 * s), (x + 0.75 * s, y - 0.38 * s))):
        c.segment(p, q, color=colour, width=2.4 * s if s > 0.5 else 1.5, dash=dash, layer=FILL)


@figure("e4-02-hydrogen-between-chairs", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="A ball with the letter H in the middle and four chairs around it: lost to space, in the sea, in minerals as OH, and in the core with a question mark. The last chair is dashed.")
def hydrogen(c):
    """E4, Chapter 2, fig:gds-hydrogen."""
    page(c, FULL, 2.4)
    c.circle((6.75, 3.35), 0.55, fill=tint(AIR, 0.6), color=AIR, width=1.4, layer=FILL)
    words(c, 6.75, 3.35, "H")
    for x, y, t, colour, dash in ((2.0, 4.65, "lost to space", AIR, "solid"), (10.7, 4.65, "in the sea", AIR, "solid"), (2.0, 1.9, "in minerals, as OH", ROCK, "solid"),
                                  (10.7, 1.9, "in the core?", IRON, "dashed")):
        chair(c, x, y, 0.85, colour, dash)
        words(c, x + 0.3, y - 1.0, t)
        side = 1 if x > 6 else -1
        up = 1 if y > 3.35 else -1
        arrow(c, (6.75 + side * 0.62, 3.35 + up * 0.22), (6.75 + side * 2.9, 3.35 + up * 0.95), dash=dash)
    words(c, 12.35, 1.95, "?", colour=IRON)
    says(c, 13.35, 0.35, "drawn")


@figure("e4-02-before-and-after-the-core", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="An arrow of time without dates with three stations. First, gases stay outside a small warm body. Second, metal sinks to the core. Then a shut door, and after it a question: late stones? Third, melt rises and crystals stay.")
def timeline(c):
    """E4, Chapter 2, fig:gds-timeline."""
    page(c, FULL, 2.5)
    c.path([(0.3, 2.3), (13.2, 2.3)], arrow="->", color=LINE, width=2.0)
    for x, t in ((1.95, "1. gases stay outside"), (6.0, "2. metal sinks"), (11.5, ["3. melt rises,", "crystals stay"])):
        c.circle((x, 2.3), 0.12, fill=LINE, color=LINE, width=0.6, layer=MARK)
        words(c, x, 1.75 if isinstance(t, str) else 1.55, t)
    planet(c, 1.95, 4.3, 0.75)                                               # the small warm body with its gases
    for a in range(0, 360, 45):
        ux, uy = math.cos(math.radians(a + 20)), math.sin(math.radians(a + 20))
        c.path([(1.95 + 0.9 * ux, 4.3 + 0.9 * uy), (1.95 + 1.4 * ux, 4.3 + 1.4 * uy)], arrow="->", color=AIR, width=1.4)
    planet(c, 6.0, 4.3, 1.4, 0.5)
    for a in (35, 100, 160, 215, 280, 335):
        ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.path([(6.0 + 1.25 * ux, 4.3 + 1.25 * uy), (6.0 + 0.8 * ux, 4.3 + 0.8 * uy)], arrow="->", color=IRON, width=1.5)
    rect(c, 8.2, 2.75, 9.0, 4.6, colour="#5B3A1E", width=1.2, fill="#A87546", layer=FILL)
    dot(c, 8.82, 3.6, "#3B2410", 0.06)
    words(c, 8.6, 4.95, "door shut")
    words(c, 8.75, 1.75, "late stones?", colour=MELT)
    lead(c, (8.95, 2.0), (9.3, 2.25))
    planet(c, 11.5, 4.3, 1.4, 0.5)
    for a in (40, 90, 140):
        ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.path([(11.5 + 0.8 * ux, 4.3 + 0.8 * uy), (11.5 + 1.3 * ux, 4.3 + 1.3 * uy)], arrow="->", color=MELT, width=1.6)
    left(c, 0.1, 0.4, "no dates here: see Chapter 7", colour="mutedtext")
    says(c, 13.35, 0.4, "drawn, not to scale")


@figure("e4-02-a-golden-shell", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A cut street with a golden layer of 9 cm on it, all the gold of the Earth, and beside it a shoe 10 cm high. At the foot of the layer a dark line shows, in the same scale, the 0.7 mm that are in the rocks.")
def golden_shell(c):
    """E4, Chapter 2, fig:gds-shell."""
    page(c, FULL, 2.55)
    cm, y0 = 0.31, 1.75
    # all the gold as a shell on the Earth: 0.150 ppm of 5.9722e24 kg with 19.3 g/cm3 on a ball of 6371 km
    thick = 0.150e-6 * 5.9722e24 / 19300 / (4 * math.pi * 6.371e6**2) * 100
    rocks = 1.7e-9 * (1 - SHARE) * 5.9722e24 / 19300 / (4 * math.pi * 6.371e6**2) * 1000
    assert abs(thick - 9.1) < 0.05 and round(rocks, 1) == 0.7
    rect(c, 0.1, 1.1, 13.35, y0, colour="#4B4E55", width=0.6, fill="#8B8E95", layer=BACK)
    rect(c, 0.1, y0, 4.6, y0 + thick * cm, colour="#8A6A08", width=0.8, fill=GOLD, layer=FILL)
    rect(c, 0.1, y0, 4.6, y0 + rocks / 10 * cm, colour=None, width=0, fill="#3B2A00", layer=MARK)
    left(c, 0.3, y0 + thick * cm + 0.65, ["9 cm: all the gold", "of the Earth"])
    left(c, 5.0, 5.42, ["0.7 mm: the gold", "in the rocks"])
    c.path([(5.6, 4.9), (5.0, 2.2), (4.62, y0 + 0.03)], color=GREY, width=0.8, layer=MARK)
    # the shoe, 10 cm high and 27 cm long
    s = 6.0
    pts = [(0, 0.8), (0.1, 6), (0.3, 10), (7.5, 10), (9.0, 8.3), (13, 6.3), (19, 5.3), (24, 4.4), (26.6, 2.8), (27, 0.8)]
    shift = 4.3
    c.path([(s + shift * 0 + x * cm * 0.83, y0 + y * cm) for x, y in pts], closed=True, color="#26323F", width=1.2, fill="#5C7A99", layer=FILL, smooth=False)
    rect(c, s - 0.05, y0, s + 27.2 * cm * 0.83, y0 + 0.85 * cm, colour="#26323F", width=1.0, fill="#F1EDE4", layer=FILL)
    for k in range(3):
        x, y = s + (10.2 + 2.6 * k) * cm * 0.83, y0 + (7.4 - 1.0 * k) * cm
        c.segment((x - 0.2, y - 0.25), (x + 0.25, y + 0.2), color="#F1EDE4", width=1.8, layer=MARK)
    c.segment((13.0, y0), (13.0, y0 + 10 * cm), width=1.2)
    for y in (y0, y0 + 10 * cm):
        c.segment((12.88, y), (13.12, y), width=1.2)
    words(c, 12.75, y0 + 10 * cm + 0.3, "10 cm")
    says(c, 13.35, 0.4, "computed, for 0.150 ppm of gold")


@figure("e4-02-too-much-gold", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Gold in the rock of the Earth in ppb. A cold choice would leave 0.046, too little to see. With 0.75 percent late stones it would be 1.71. Found are 1.7 plus or minus 0.5.")
def too_much(c):
    """E4, Chapter 2, fig:gds-surplus."""
    page(c, FULL, 2.75)
    x0, y0, unit = 1.0, 1.75, 1.75
    cold = 150 / (0.325e4 + 0.675)
    late = cold + 0.0075 * 150 / 0.675
    assert f"{cold:.3f}" == "0.046" and f"{late:.2f}" == "1.71"
    for v in (0, 0.5, 1, 1.5, 2, 2.5):
        c.segment((x0, y0 + v * unit), (13.3, y0 + v * unit), color="light", width=0.7, layer=BACK)
        words(c, x0 - 0.05, y0 + v * unit, f"{v:g}", pos="left")
    c.segment((x0, y0), (x0, y0 + 2.5 * unit + 0.1), width=1.0)
    c.segment((x0, y0), (13.3, y0), width=1.0)
    left(c, 0.1, 6.65, "ppb gold in the rock of the Earth", colour="mutedtext")
    for x, v, t in ((3.0, cold, "0.046"), (7.0, late, "1.71")):
        rect(c, x - 0.75, y0, x + 0.75, y0 + v * unit, colour="#8A6A08", width=0.9, fill=GOLD, layer=FILL)
        words(c, x, y0 + v * unit + 0.28, t)
    c.segment((11.0, y0 + 1.2 * unit), (11.0, y0 + 2.2 * unit), color="ink", width=1.4)
    for v in (1.2, 2.2):
        c.segment((10.85, y0 + v * unit), (11.15, y0 + v * unit), color="ink", width=1.4)
    dot(c, 11.0, y0 + 1.7 * unit, r=0.12)
    left(c, 11.35, y0 + 1.7 * unit, "1.7 ± 0.5")
    words(c, 3.0, 1.3, "cold choice")
    words(c, 7.0, 1.3, r"with 0.75 \% late stones")
    words(c, 11.0, 1.3, "found")
    says(c, 13.35, 0.4, "computed; found: Blanchard and others 2026")


@figure("e4-02-check-surplus-or-story", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="Six cards. 1: the rocks have 1.7 plus or minus 0.5 ppb gold. 2: with D of 10,000 the core should have left 0.046 ppb. 3: after the core, stones with 0.75 percent of the mass of the Earth fell. 4: the platinum metals in the mantle have roughly the ratios of the chondrites. 5: metal parted from stone in a deep, hot melt, and this is why so much gold stayed. 6: in experiments at 40 to 81 GPa D falls as it gets hotter.")
def surplus(c):
    """E4, Chapter 2, fig:gds-check-surplus."""
    page(c, FULL, 2.85)
    texts = (["The rocks have", "1.7 ± 0.5 ppb gold."], ["With $D$ = 10,000 the core should", "have left 0.046 ppb."],
             ["After the core, stones with", r"0.75 \% of the mass of the Earth fell."], ["The platinum metals in the mantle", "have roughly the ratios", "of the chondrites."],
             ["Metal parted from stone in a deep,", "hot melt, and this is why", "so much gold stayed."], ["In experiments at 40 to 81 GPa", "$D$ falls as it gets hotter."])
    for i, t in enumerate(texts):
        x, y = 0.1 + 6.72 * (i % 2), 6.95 - 2.05 * (i // 2)
        card(c, x, y - 1.8, x + 6.5, y, colour=GREY, share=0.95)
        words(c, x + 0.4, y - 0.9, str(i + 1), colour=MELT)
        lines = [r"\strut " + s if s.startswith("$") else s for s in t]
        left(c, x + 0.85, y - 0.9, lines)
    says(c, 13.35, 0.4, "our sentences")
