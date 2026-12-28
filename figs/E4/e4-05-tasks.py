"""E4, Chapter 5: the paper of the fit, the squares of the game, four figures of the problems, and the summary."""

import math

# names
from _e4_ppm import (ARTH, BACK, FILL, FULL, GREY, MAIN, MELT, OLIV, ONE, PLAG, SIX, START, THREE, TWO, W, _rows, batch, curve, dot, figure, kept, mark, over, page, panel, pattern, plot, rect,
                     ring, says, tint, trail, with_garnet, words)
# end


@figure("e4-05-lab-paper-for-the-fit", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Paper with a scale of equal factors from 5 to 100 upwards and six upright lines for cerium, neodymium, samarium, europium, ytterbium and lutetium. Six dots show basalt 561-1-1: 40.9, 28.0, 21.8, 20.0, 14.8 and 18.0.")
def paper(c):
    page(c, FULL, 3.6)
    at = pattern(c, (1.2, 1.0, W - 0.6, 8.2), (5, 100), (5, 6, 7, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 70, 80, 100), elements=SIX)
    stone = over("561-1-1", SIX)
    assert [round(v, 1) for v in stone.values()] == [40.9, 28.0, 21.8, 20.0, 14.8, 18.0]
    for e, v in stone.items():
        dot(c, *at(e, v), "ink", r=0.11)
    says(c, W - 0.2, 0.3, "measured dots")


@figure("e4-05-lab-guests-and-seats", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Forty squares in four rows of ten. The first four, in the top row, are melt, each with a place. The other 36 are crystal, and nine of them have a seat, drawn as an open ring.")
def seats(c):
    page(c, FULL, 2.1)
    s, x0, y0 = 0.95, 0.4, 0.9
    seat = {(0, 6), (0, 9), (1, 2), (1, 5), (1, 8), (2, 1), (2, 6), (3, 3), (3, 8)}
    assert len(seat) == 9 and not any(r == 0 and k < 4 for r, k in seat)
    for r in range(4):
        for k in range(10):
            x, y = x0 + s * k, y0 + s * (3 - r)
            melt = r == 0 and k < 4
            rect(c, x, y, x + s, y + s, colour="ink", width=0.7, fill=tint(MELT, 0.5) if melt else tint(OLIV, 0.7), layer=FILL)
            if melt or (r, k) in seat:
                c.circle((x + s / 2, y + s / 2), 0.22, fill="#FFFFFF", color="ink", width=1.2, layer=MAIN)
    words(c, 10.3, 4.2, ["4 places", "in the melt"], pos="right", colour=MELT)
    words(c, 10.3, 2.3, ["9 seats", "in 36 squares", "of crystal"], pos="right", colour=OLIV)
    says(c, W - 0.2, 0.4, "drawn")


@figure("e4-05-problem-strontium-line", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A straight line from 0.014 at no plagioclase to 1.83 at 100 percent plagioclase. The upright axis is the partition coefficient of strontium from 0 to 2.")
def strontium(c):
    page(c, FULL, 2.4)
    at = plot(c, (1.4, 1.25, 11.8, 5.1), (0, 100), (0, 2), (0, 25, 50, 75, 100), (0, 0.5, 1, 1.5, 2), "share of plagioclase in percent", "partition coefficient of strontium", grid=True)
    curve(c, at, lambda u: ARTH["Sr"][0] + (ARTH["Sr"][3] - ARTH["Sr"][0]) * u / 100, 0, 100, colour=PLAG, width=2.4)
    says(c, W - 0.2, 0.5, "computed")


@figure("e4-05-problem-a-steep-end", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A pattern of seven rare earths. It falls from 49 for cerium to 20 for gadolinium and then steeply to 3.7 for ytterbium and 3.5 for lutetium.")
def steep(c):
    page(c, FULL, 2.6)
    names = ("Ce", "Nd", "Sm", "Eu", "Gd", "Yb", "Lu")
    at = pattern(c, (1.2, 1.2, 11.8, 5.7), (1, 100), (1, 2, 5, 10, 20, 50, 100), elements=names)
    lava = {e: batch(0.04, e, with_garnet(0.06), 3.0) for e in names}
    assert [round(v, 1) for v in lava.values()] == [49.4, 41.7, 30.6, 27.3, 20.2, 3.7, 3.5]
    c.path([at(e, v) for e, v in lava.items()], color=ONE, width=2.0)
    for e, v in lava.items():
        ring(c, *at(e, v), ONE)
    says(c, W - 0.2, 0.3, "invented")


@figure("e4-05-problem-three-lavas", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A plot with powers of ten on both axes, P from 50 to 1000 ppm and Q from 20 to 200 ppm. Three rings: lava 1 at 402 and 85, lava 2 at 118 and 58, lava 3 at 200 and 40.")
def lavas(c):
    page(c, FULL, 2.7)
    x0, y0, x1, y1 = 1.4, 1.25, 11.8, 5.9

    def at(p, q):
        return x0 + (x1 - x0) * math.log10(p / 50) / math.log10(20), y0 + (y1 - y0) * math.log10(q / 20) / 1

    for p in (50, 100, 200, 500, 1000):
        c.segment((at(p, 20)[0], y0), (at(p, 20)[0], y1), color="light", width=0.7, layer=BACK)
        words(c, at(p, 20)[0], y0 - 0.32, str(p))
    for q in (20, 50, 100, 200):
        c.segment((x0, at(50, q)[1]), (x1, at(50, q)[1]), color="light", width=0.7, layer=BACK)
        words(c, x0 - 0.1, at(50, q)[1], str(q), pos="left", gap=1.5)
    c.path([(x0, y0), (x1 + 0.2, y0)], width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    words(c, x0 - 0.3, y1 + 0.6, "Q in ppm", pos="right", colour="mutedtext")
    words(c, (x0 + x1) / 2, 0.5, "P in ppm", colour="mutedtext")
    for k, (p, q) in enumerate(((402, 85), (118, 58), (200, 40)), 1):
        x, y = at(p, q)
        ring(c, x, y, ONE)
        words(c, x + 0.2, y, str(k), pos="right", colour=ONE)
    says(c, W - 0.2, 0.5, "invented")


@figure("e4-05-problem-two-ranges", size=(FULL, 1.8), aspect="auto", kind="graph",
        alt="Two bars on a scale of powers of ten from 0.001 to 1, for orthopyroxene. Cerium goes from 0.0026 to 0.038 with a mean of 0.024. Ytterbium goes from 0.11 to 0.67 with a mean of 0.34.")
def ranges(c):
    page(c, FULL, 1.8)
    x0, x1, y0, y1 = 2.6, W - 0.7, 1.35, 4.1
    rows = {r["element"]: (float(r["low"]), float(r["high"])) for r in _rows("low-and-high.csv", "partition-arth") if r["mineral"] == "orthopyroxene"}

    def px(v):
        return x0 + (x1 - x0) * (math.log10(v) + 3) / 3

    for p, t in ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1")):
        c.segment((px(10**p), y0), (px(10**p), y1), color="light", width=0.8)
        words(c, px(10**p), y0 - 0.32, t)
    c.path([(x0, y1), (x0, y0), (x1 + 0.2, y0)], width=1.0)
    for e, name, y, colour in (("Ce", "cerium", 3.35, ONE), ("Yb", "ytterbium", 2.2, TWO)):
        lo, hi = rows[e]
        rect(c, px(lo), y - 0.2, px(hi), y + 0.2, colour=colour, width=1.0, fill=tint(colour, 0.7), layer=FILL)
        mark(c, px(ARTH[e][1]), y, "ink")
        words(c, x0 - 0.2, y, name, pos="left", colour=colour)
    words(c, x0, 0.5, "partition coefficient in orthopyroxene", pos="right", colour="mutedtext")
    says(c, W - 0.2, 0.5, "measured pairs")


@figure("e4-05-summary-a-dye-with-rules", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Four small patterns. One falls evenly: a small melted share. One falls steeply at its right end: garnet stayed behind. One has a notch at europium: plagioclase held it. One rises from left to right: the rock had melted before.")
def summary(c):
    page(c, FULL, 2.5)
    names = ("Ce", "Nd", "Sm", "Eu", "Gd", "Yb", "Lu")
    small = {e: batch(0.02, e) for e in names}
    steep_end = {e: batch(0.04, e, with_garnet(0.06)) for e in names}
    notch = {e: 12 * 0.2 ** (ARTH[e][3] - 1) for e in names}
    before = {e: kept(0.07, e) for e in names}
    w = (W - 1.0) / 4
    for k, (vals, colour, what, why) in enumerate(((small, ONE, "a slope", ["a small", "melted share"]), (steep_end, TWO, "a steep end", ["garnet", "stayed behind"]),
                                                   (notch, PLAG, "a notch", ["plagioclase", "held europium"]), (before, THREE, "a rise", ["the rock had", "melted before"]))):
        x0 = 0.2 + k * (w + 0.2)
        panel(c, x0, 0.75, x0 + w, 6.15, what)
        logs = {e: math.log10(v) for e, v in vals.items()}
        mid = (max(logs.values()) + min(logs.values())) / 2
        pts = [(x0 + 0.4 + (w - 0.8) * (n - 58) / 13, 3.75 + 1.75 * (logs[e] - mid)) for e, n in zip(names, (58, 60, 62, 63, 64, 70, 71))]
        c.path([(x0 + 0.25, 2.3), (x0 + w - 0.2, 2.3)], width=0.8)
        c.path(pts, color=colour, width=2.0, layer=MAIN)
        for p in pts:
            mark(c, *p, colour)
        words(c, x0 + w / 2, 1.5, why, line=0.45)
    assert START == 2.7
    says(c, W - 0.2, 0.35, "model")
