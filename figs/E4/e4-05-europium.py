"""E4, Chapter 5, Section 5.5: europium with two and three charges, notch and hill, two rocks of the Moon, the ocean of melt, and the check on three missing points."""

import math

# names
from _e4_ppm import (ARTH, DARK, FILL, FULL, GREY, MAIN, MELT, OLIV, ONE, PLAG, PYROX, TWO, W, arrow, column, dot, figure, mark, page, panel, pattern, rect, ring, says, tint, trail, words)
# end

MOON = {"Apollo": column("basalt_apollo_11_ppm"), "bright": column("anorthosite_15415_ppm")}


def anomaly(v):
    return v["Eu"] / math.sqrt(v["Sm"] * v["Gd"])


@figure("e4-05-europium-has-two-charges", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Five discs to one scale. Samarium with three charges 107.9 picometres, europium with three charges 106.6, gadolinium with three charges 105.3. To the right europium with two charges 125 and strontium with two charges 126.")
def charges(c):
    page(c, FULL, 1.75)
    for x, name, r, colour in ((1.3, "Sm^{3+}", 107.9, ONE), (3.65, "Eu^{3+}", 106.6, TWO), (6.0, "Gd^{3+}", 105.3, ONE), (9.15, "Eu^{2+}", 125, TWO), (11.95, "Sr^{2+}", 126, PLAG)):
        c.circle((x, 2.7), r / 108, fill=tint(colour, 0.55), color=colour, width=1.2, layer=FILL)
        words(c, x, 2.7, rf"$\mathrm{{{name}}}$")
        words(c, x, 1.15, f"{r:g} pm")
    says(c, W - 0.2, 0.4, "measured in crystals")


@figure("e4-05-a-notch-and-its-twin", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Left: samarium, europium and gadolinium in three states. A flat line at 1. The melt that is left has 1.91, 1.58 and 1.91, a small notch. The plagioclase that left has 0.09, 0.42 and 0.09, a high hill.")
def twin(c):
    page(c, FULL, 2.7)
    x0, y0, x1, y1 = 1.4, 1.2, 8.6, 6.0

    def at(k, v):
        return x0 + 1.2 + 2.4 * k, y0 + (y1 - y0) * (math.log10(v) + 1.3) / 1.9

    for v in (0.1, 0.2, 0.5, 1, 2):
        c.segment((x0, at(0, v)[1]), (x1, at(0, v)[1]), color="light", width=0.7)
        words(c, x0 - 0.1, at(0, v)[1], f"{v:g}", pos="left", gap=1.5)
    c.path([(x0, y0), (x1 + 0.2, y0)], width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    words(c, x0 - 0.3, y1 + 0.6, "over the start", pos="right", colour="mutedtext")
    melt = [0.5 ** (ARTH[e][3] - 1) for e in ("Sm", "Eu", "Gd")]
    left = [2 - m for m in melt]
    assert [round(m, 2) for m in melt] == [1.91, 1.58, 1.91] and [round(m, 2) for m in left] == [0.09, 0.42, 0.09]
    for vals, colour, dash in ((melt, MELT, "solid"), ([1, 1, 1], GREY, "dashed"), (left, PLAG, "solid")):
        pts = [at(k, v) for k, v in enumerate(vals)]
        c.path(pts, color=colour, width=2.1, dash=dash, layer=MAIN)
        if colour != GREY:
            for p in pts:
                mark(c, *p, colour)
    for k, s in enumerate(("Sm", "Eu", "Gd")):
        words(c, at(k, 1)[0], y0 - 0.33, s)
    words(c, x1 + 0.15, at(0, 1.91)[1], "the melt that is left", pos="right", colour=MELT)
    words(c, x1 + 0.15, at(0, 1)[1], "the melt before", pos="right", colour="mutedtext")
    words(c, x1 + 0.15, at(0, 0.13)[1], ["the plagioclase", "that left"], pos="right", colour=PLAG)
    says(c, W - 0.2, 0.35, "model")


@figure("e4-05-two-moon-rocks", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two patterns on powers of ten. The dark basalt of Apollo 11 lies near 90 and has a notch at europium, 33. The bright anorthosite 15415 lies between 0.1 and 0.6 and has a single high point at europium, 13.5.")
def moon(c):
    page(c, FULL, 2.9)
    names = tuple(MOON["bright"])
    at = pattern(c, (1.3, 1.2, 9.6, 6.4), (0.05, 200), (0.1, 1, 10, 100), elements=names)
    assert abs(anomaly(MOON["Apollo"]) - 0.35) < 0.005 and 48.5 < anomaly(MOON["bright"]) < 49.5
    trail(c, at, MOON["Apollo"], DARK, sign=dot, width=2.0)
    trail(c, at, MOON["bright"], TWO, sign=dot, width=2.0)
    words(c, 9.8, at("Yb", MOON["Apollo"]["Yb"])[1], ["dark basalt,", "Apollo 11"], pos="right", colour=DARK)
    words(c, 9.8, at("Yb", MOON["bright"]["Yb"])[1], ["bright stone", "15415"], pos="right", colour=TWO)
    says(c, W - 0.2, 0.3, "measured")


def crystals(c, x0, x1, y, n, colour, seed):
    v = seed
    for k in range(n):
        v = (v * 7919 + 104729) % 1000003
        x = x0 + (x1 - x0) * (k + 0.5) / n
        dy = 0.18 * ((v % 100) / 100 - 0.5)
        c.polygon([(x - 0.11, y + dy - 0.07), (x + 0.11, y + dy - 0.07), (x + 0.11, y + dy + 0.07), (x - 0.11, y + dy + 0.07)], fill=colour, color="ink", width=0.4, layer=MAIN)


@figure("e4-05-an-ocean-of-melt", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Three steps. One: a deep layer of melt, dark crystals sink to its floor. Two: bright crystals of plagioclase float to the top, and the dark layer below is thick. Three: under a bright crust a part of the dark layer melts, and the melt rises through the crust and flows out as dark basalt.")
def ocean(c):
    page(c, FULL, 2.8)
    w = (W - 0.4 - 0.4) / 3
    titles = ("dark crystals sink", "bright ones float", "the dark layer melts")
    for k, title in enumerate(titles):
        x0 = 0.2 + k * (w + 0.2)
        x1 = x0 + w
        words(c, (x0 + x1) / 2, 6.6, title)
        rect(c, x0, 1.7, x1, 6.1, colour=None, width=0, fill=tint(MELT, 0.62) if k < 2 else tint(PYROX, 0.45), layer=FILL)
        if k == 0:
            rect(c, x0, 1.7, x1, 2.4, colour=None, width=0, fill=tint(PYROX, 0.45), layer=FILL)
            for j, y in enumerate((2.75, 3.6, 4.5)):
                crystals(c, x0 + 0.2, x1 - 0.2, y, 5 - j, OLIV, 11 + j)
            arrow(c, x1 - 0.5, 5.6, x1 - 0.5, 4.9)
            words(c, x0 + 1.5, 5.4, "melt")
        elif k == 1:
            rect(c, x0, 1.7, x1, 4.2, colour=None, width=0, fill=tint(PYROX, 0.45), layer=FILL)
            words(c, (x0 + x1) / 2, 2.9, ["olivine and", "pyroxene"], line=0.45)
            for j, y in enumerate((5.95, 5.72, 5.0)):
                crystals(c, x0 + 0.1, x1 - 0.1, y, (12, 12, 4)[j], "#F5F5F4", 21 + j)
            arrow(c, x1 - 1.05, 4.4, x1 - 1.05, 5.45)
        else:
            rect(c, x0, 5.1, x1, 6.1, colour="ink", width=0.8, fill="#F5F5F4", layer=FILL)
            words(c, x0 + 1.15, 5.6, ["bright crust,", "with a hill"], line=0.42)
            c.polygon([(x0 + 2.55, 2.6), (x0 + 3.5, 2.6), (x0 + 3.15, 3.6), (x0 + 3.12, 5.95), (x0 + 2.92, 5.95), (x0 + 2.9, 3.6)], fill=MELT, color=None, width=0, layer=MAIN)
            c.polygon([(x0 + 2.45, 6.1), (x0 + 3.95, 6.1), (x0 + 3.75, 5.85), (x0 + 2.65, 5.85)], fill=DARK, color=None, width=0, layer=MAIN)
            words(c, x0 + 1.25, 3.9, ["dark layer", "with a notch"], line=0.45)
        rect(c, x0, 1.7, x1, 6.1, colour="ink", width=1.0, fill=None)
        words(c, (x0 + x1) / 2, 1.3, ("early", "after four fifths", "much later")[k], colour="mutedtext")
    says(c, W - 0.2, 0.5, "drawn, not to scale")


@figure("e4-05-check-notch-or-hill", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Three small patterns of samarium and gadolinium with an empty place for europium between them. A: a melt from which plagioclase has left. B: the plagioclase that left. C: a melt from which only olivine has left.")
def check(c):
    page(c, FULL, 2.4)
    w = (W - 0.8) / 3
    for k, (name, what, lv) in enumerate((("A", ["melt, after", "plagioclase left"], (3.5, 3.5)), ("B", ["the plagioclase", "that left"], (2.3, 2.3)), ("C", ["melt, after", "only olivine left"], (3.4, 3.4)))):
        x0 = 0.2 + k * (w + 0.2)
        panel(c, x0, 0.75, x0 + w, 5.9)
        words(c, x0 + 0.35, 5.5, f"${name}$")
        words(c, x0 + w / 2 + 0.2, 5.3, what, line=0.45)
        xs = [x0 + w * f for f in (0.22, 0.5, 0.78)]
        c.path([(x0 + 0.3, 1.45), (x0 + w - 0.3, 1.45)], width=0.9)
        for x, s in zip(xs, ("Sm", "Eu", "Gd")):
            words(c, x, 1.1, s)
            c.segment((x, 1.45), (x, 4.4), color="light", width=0.6)
        c.path([(xs[0], lv[0]), (xs[2], lv[1])], color=GREY, width=1.4, dash="dashed", layer=MAIN)
        for x, y in ((xs[0], lv[0]), (xs[2], lv[1])):
            ring(c, x, y, ONE)
    says(c, W - 0.2, 0.35, "invented")
