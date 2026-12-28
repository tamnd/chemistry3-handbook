"""E4, Chapter 4: the figures of the section on the three ways to melt a rock without a fire."""

import math
import random

from _e4_01 import (
    BACK,
    CRUST,
    FILL,
    GREY,
    LINE,
    MAIN,
    MARK,
    MELT,
    WRONG,
    arrow,
    lead,
    left,
    mark,
    page,
    rect,
    says,
    tint,
    words,
)
from _e4_04 import (
    CROSSING,
    GARNET,
    OLIVINE,
    PLAGIOCLASE,
    WATER,
    drops,
    pressure,
    rising,
    start_of_melting,
    table,
)
from chb.figlib import FULL, figure

DRY = "#3E4A6B"                      # the start of melting


def deep(c, box, ts, tticks, kms, kticks):
    """Axes with the temperature along the top and the depth downwards. Gives the function from (°C, km) to the page."""
    x0, y0, x1, y1 = box

    def at(t, km):
        return x0 + (x1 - x0) * (t - ts[0]) / (ts[1] - ts[0]), y1 - (y1 - y0) * km / kms

    c.path([(x0, y1), (x1 + 0.3, y1)], arrow="->", width=1.0)
    c.path([(x0, y1), (x0, y0 - 0.3)], arrow="->", width=1.0)
    for t in tticks:
        x = at(t, 0)[0]
        c.segment((x, y1), (x, y1 + 0.08), width=0.8)
        words(c, x, y1 + 0.32, str(t))
    for km in kticks:
        y = at(ts[0], km)[1]
        c.segment((x0 - 0.08, y), (x0, y), width=0.8)
        words(c, x0 - 0.1, y, str(km), pos="left", gap=1.5)
    words(c, (x0 + x1) / 2, y1 + 0.82, "temperature in °C", colour="mutedtext")
    words(c, x0 - 1.0, y0 - 0.55, "depth in km", pos="right", colour="mutedtext", gap=0)
    return at


def down(c, at, f, a, b, colour, width=2.0, dash="solid", n=80):
    """A curve that gives the temperature from the depth, between two depths."""
    c.path([at(f(a + (b - a) * i / n), a + (b - a) * i / n) for i in range(n + 1)], color=colour, width=width, dash=dash, layer=MAIN)


@figure("e4-04-pressure-holds-it-solid", size=(FULL, 3.55), aspect="auto", kind="phase-map",
        alt="Depth downwards from 0 to 120 km against the temperature. The start of melting goes from 1121 °C at the top to about 1560 °C at 120 km. The way of a rising rock is steeper: 1410 °C at 120 km. The two lines cross at about 67 km and 1383 °C, and there melting begins. Above it the way is dashed: if it did not melt.")
def holds(c):
    """E4, Chapter 4, fig:fdr-pressure."""
    page(c, FULL, 3.55)
    x0, y0, x1, y1 = box = (1.5, 1.35, 11.3, 7.75)
    at = deep(c, box, (1100, 1600), (1100, 1200, 1300, 1400, 1500, 1600), 120, (0, 20, 40, 60, 80, 100, 120))
    line = [at(start_of_melting(1.2 * i), 1.2 * i) for i in range(101)]
    c.path([(x0, y1), *line, (x0, y0)], closed=True, color=None, width=0, fill=tint(OLIVINE, 0.86), layer=BACK)
    c.path([(x1, y1), *line, (x1, y0)], closed=True, color=None, width=0, fill=tint(MELT, 0.88), layer=BACK)
    down(c, at, start_of_melting, 0, 120, DRY, 2.2)
    down(c, at, rising, CROSSING, 120, OLIVINE, 2.4)
    down(c, at, rising, 0, CROSSING, OLIVINE, 1.8, dash="dashed")
    arrow(c, at(rising(104), 104), at(rising(94), 94), colour=OLIVINE, width=2.4)
    p = at(rising(CROSSING), CROSSING)
    mark(c, *p)
    words(c, 9.35, p[1] + 0.62, ["melting begins", "1383 °C, 67 km"], colour=MELT)
    lead(c, (p[0] + 0.14, p[1] + 0.05), (7.95, p[1] + 0.52))
    left(c, 1.85, at(0, 24)[1], ["solid"], colour=OLIVINE)
    left(c, 1.75, at(0, 70)[1], ["start of melting,", "dry mantle"], colour=DRY)
    q = at(start_of_melting(58), 58)
    lead(c, (4.35, at(0, 68)[1]), (q[0] - 0.05, q[1]))
    words(c, 5.0, at(0, 104)[1], "rising rock", colour=OLIVINE)
    q = at(rising(108), 108)
    lead(c, (6.0, at(0, 105)[1]), (q[0] - 0.08, q[1]))
    words(c, 9.35, at(0, 14)[1], ["if it", "did not melt"], colour=OLIVINE)
    q = at(rising(16), 16)
    lead(c, (8.2, at(0, 15)[1]), (q[0] + 0.08, q[1]))
    x = 12.05
    deepest = pressure(120)
    c.segment((x, y1), (x, y0), width=1.0)
    for g in (0, 1, 2, 3):
        y = y1 - (y1 - y0) * g / deepest
        c.segment((x, y), (x + 0.08, y), width=0.8)
        words(c, x + 0.1, y, str(g), pos="right", gap=1.5)
    words(c, 12.3, y1 + 0.82, "GPa", colour="mutedtext")
    says(c, 13.35, 0.3, "computed after Hirschmann 2000")


# ------------------------------------------------------------------------------------------ water and the network
def ball(c, x, y, letters, r=0.27, colour=GARNET, share=0.55):
    c.circle((x, y), r, fill=tint(colour, share), color=colour, width=0.9, layer=MARK)
    words(c, x, y, letters)


def tetrahedron(c, x, y, side, skip=(), mirror=1):
    """A silicon with four oxygens, drawn flat: one above, one below at the back, two at the sides. Gives the four places."""
    places = {"up": (x, y + side), "in": (x + mirror * side * 0.95, y - side * 0.42), "out": (x - mirror * side * 0.95, y - side * 0.42), "low": (x - mirror * side * 0.12, y - side * 0.95)}
    for a, b in (("up", "in"), ("up", "out"), ("in", "low"), ("low", "out"), ("up", "low")):
        c.segment(places[a], places[b], color=GREY, width=0.7, layer=BACK)
    c.path([places[k] for k in ("up", "in", "low", "out")], closed=True, color=None, width=0, fill=tint(GREY, 0.86), layer=BACK)
    for q in places.values():
        c.segment((x, y), q, color=LINE, width=1.3, layer=MAIN)
    c.circle((x, y), 0.24, fill=tint(DRY, 0.55), color=DRY, width=0.9, layer=MARK)
    words(c, x, y, "Si")
    for k, q in places.items():
        if k not in skip:
            ball(c, *q, "O")
    return places


def hydrogen(c, p, q):
    """A hydrogen at q, bound to the oxygen at p."""
    c.segment(p, q, color=LINE, width=1.3, layer=MAIN)
    c.circle(q, 0.19, fill="#ffffff", color=WATER, width=1.0, layer=MARK)
    words(c, *q, "H")


@figure("e4-04-water-as-a-key", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Left, two tetrahedra of silicon and oxygen that share one oxygen, the bridge, and a molecule of water. An arrow. Right, two tetrahedra apart from each other, each with an OH at the corner where the bridge was.")
def key(c):
    """E4, Chapter 4, fig:fdr-water."""
    page(c, FULL, 2.35)
    y, side = 3.05, 1.15
    wide = side * 0.95
    joint = 3.0
    tetrahedron(c, joint - wide, y, side, skip=("in",))
    tetrahedron(c, joint + wide, y, side, mirror=-1)
    words(c, joint, 5.3, "bridge", colour=GARNET)
    lead(c, (joint, 5.08), (joint, y - 0.42 * side + 0.3))
    w = (5.65, 4.75)
    for s in (-1, 1):
        hydrogen(c, w, (w[0] + s * 0.42, w[1] - 0.34))
    ball(c, *w, "O", colour=WATER)
    words(c, w[0], 5.4, "water", colour=WATER)
    arrow(c, (6.05, y - 0.1), (7.2, y - 0.1), width=1.8)
    a = tetrahedron(c, 8.55, y, side)
    b = tetrahedron(c, 12.05, y, side, mirror=-1)
    hydrogen(c, a["in"], (a["in"][0] + 0.12, a["in"][1] + 0.52))
    hydrogen(c, b["in"], (b["in"][0] - 0.12, b["in"][1] + 0.52))
    words(c, 10.3, 5.3, "no bridge", colour=WATER)
    lead(c, (10.3, 5.08), (10.3, y - 0.42 * side + 0.05))
    says(c, 13.35, 0.45, "drawn, other neighbours left out")


# ------------------------------------------------------------------------------------------ three places
@figure("e4-04-three-places", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A section through the outer Earth. Left a ridge where two plates part, with drops of melt below it. In the middle an island on a plate, with hotter rock that rises below it. Right a trench where one plate sinks under another, water that leaves it, drops of melt above it and volcanoes on the upper plate. Below them stand the words less pressure; hotter rock, less pressure; water.")
def places(c):
    """E4, Chapter 4, fig:fdr-places."""
    page(c, FULL, 3.0)
    x0, x1, y0, sea = 0.1, 13.35, 1.95, 5.75
    ridge, island, trench = 2.2, 6.35, 9.35

    def floor(x):
        y = 4.95 + 0.4 * math.exp(-abs(x - ridge) / 0.7)
        if x > trench - 1.2:
            y -= 0.55 * ((x - trench + 1.2) / 1.2) ** 2
        return y

    def thick(x):
        return min(0.75, 0.12 + 0.36 * math.sqrt(abs(x - ridge)))

    rect(c, x0, y0, x1, 5.2, colour=None, width=0, fill=tint(OLIVINE, 0.62), layer=BACK)
    # the sea lies over the part left of the coast
    coast = 10.0
    xs = [x0 + (trench - x0) * i / 120 for i in range(121)]
    slope = [(trench, floor(trench)), (coast, sea)]
    c.path([(x0, sea), *[(x, floor(x)) for x in xs], *slope], closed=True, color=None, width=0, fill=tint(WATER, 0.72), layer=FILL)
    # the plate, and its sinking part
    low, high = [], []
    dip = math.radians(48)
    for x in xs:
        high.append((x, floor(x)))
        low.append((x, floor(x) - thick(x)))
    end = 2.3
    tip = (trench + end * math.cos(dip) * 1.05, floor(trench) - end * math.sin(dip) * 1.12)
    nx, ny = -math.sin(dip) * 0.75, -math.cos(dip) * 0.75
    c.path([*high, tip, (tip[0] + nx, tip[1] + ny), (trench - 0.62, floor(trench) - 0.72), *[p for p in reversed(low) if p[0] < trench - 0.62]],
           closed=True, color=CRUST, width=0.8, fill=tint(CRUST, 0.5), layer=MAIN)
    # the upper plate with its volcanoes
    cones = [(11.35, 0.62), (12.25, 0.5)]
    top = [(coast, sea), (10.6, 6.0)]
    for x, h in cones:
        top += [(x - 0.42, 6.05), (x - 0.07, 6.05 + h), (x + 0.07, 6.05 + h), (x + 0.42, 6.05)]
    top += [(x1, 6.05), (x1, 4.95), (trench + 0.72, 4.55), (trench, floor(trench))]
    c.path(top, closed=True, color=CRUST, width=0.8, fill=tint(CRUST, 0.68), layer=FILL)
    # the island
    s = floor(island) - 0.02
    c.path([(island - 0.95, s), (island - 0.1, sea + 0.42), (island + 0.1, sea + 0.42), (island + 0.95, s)], closed=True, color=CRUST, width=0.8, fill=tint(CRUST, 0.35), layer=MAIN)
    # hotter rock under the island
    c.path([(island - 0.42, y0), (island - 0.42, 3.3), (island - 0.95, 3.75), (island - 0.95, 4.1), (island + 0.95, 4.1), (island + 0.95, 3.75), (island + 0.42, 3.3), (island + 0.42, y0)],
           closed=True, color=None, width=0, fill=tint(WRONG, 0.62), layer=FILL)
    # melt, as single drops
    rng = random.Random(11)

    def rain(n, inside):
        spots = []
        for _ in range(4000):
            p = rng.uniform(x0, x1), rng.uniform(y0, 5.2)
            if inside(*p) and all(math.hypot(p[0] - a, p[1] - b) > 0.19 for a, b in spots):
                spots.append(p)
            if len(spots) == n:
                break
        drops(c, spots, 0.05, layer=MARK)

    rain(34, lambda x, y: 3.1 < y < 5.0 and abs(x - ridge) < 0.62 * (5.15 - y) + 0.05 and y < floor(x) - thick(x) - 0.1)
    rain(20, lambda x, y: 3.45 < y < 4.05 and abs(x - island) < 0.85)
    rain(18, lambda x, y: 3.5 < y < 4.55 and abs(x - 11.75) < 0.75)
    c.segment((ridge, 4.95), (ridge, floor(ridge)), color=MELT, width=1.4, layer=MARK)
    c.segment((island, 4.15), (island, sea + 0.4), color=MELT, width=1.4, layer=MARK)
    for x, h in cones:
        c.segment((x, 4.65), (x, 6.03 + h), color=MELT, width=1.4, layer=MARK)
    # what moves
    for x in (ridge, island):
        arrow(c, (x, 2.1), (x, 3.0), colour=OLIVINE if x == ridge else WRONG, width=2.0, layer=MARK)
    for a, b in ((1.0, 0.25), (3.4, 4.3)):
        arrow(c, (a, floor(a) - 0.22), (b, floor(b) - 0.22), width=1.4, layer=MARK)
    for t in (0.42, 0.62, 0.82):
        x, y = trench + t * (tip[0] - trench) + 0.06, floor(trench) + t * (tip[1] - floor(trench)) + 0.03
        arrow(c, (x, y), (x + 0.22, y + 0.42), colour=WATER, width=1.3, layer=MARK)
    words(c, ridge, 7.1, "ridge")
    words(c, island, 7.1, "island on a plate")
    words(c, 11.8, 7.1, "row of volcanoes")
    words(c, 9.05, 6.35, "trench")
    lead(c, (9.05, 6.13), (trench - 0.03, floor(trench) + 0.1))
    words(c, ridge, 1.42, "less pressure", colour=OLIVINE)
    words(c, island, 1.2, ["hotter rock,", "less pressure"], colour=WRONG)
    words(c, 11.6, 1.42, "water", colour=WATER)
    says(c, 13.35, 0.3, "drawn, not to scale")


# ------------------------------------------------------------------------------------------ a straight line
@figure("e4-04-a-straight-line-goes-wrong", size=(FULL, 3.4), aspect="auto", kind="phase-map",
        alt="Depth downwards from 0 to 100 km against the temperature up to 2600 °C. A straight line of 25 °C for each km runs from 10 °C to 2510 °C. It crosses the start of melting at 53 km. A grey curve, the real one, follows it at first and then bends downwards, and it stays colder than the start of melting.")
def straight(c):
    """E4, Chapter 4, fig:fdr-straight."""
    page(c, FULL, 3.4)
    box = (1.5, 1.35, 12.7, 7.35)
    at = deep(c, box, (0, 2600), (0, 500, 1000, 1500, 2000, 2500), 100, (0, 20, 40, 60, 80, 100))

    def line(km):
        return 10 + 25 * km

    a, b = 0.0, 100.0
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if line(m) < start_of_melting(m) else (a, m)
    if not 52.5 < a < 53.5:
        raise ValueError(a)
    down(c, at, start_of_melting, 0, 100, DRY, 2.2)
    down(c, at, line, 0, 100, WRONG, 2.0)
    down(c, at, lambda km: 10 + 1340 * (1 - math.exp(-25 * km / 1340)), 0, 100, GREY, 2.0, dash="dashed")
    p = at(line(a), a)
    mark(c, *p)
    words(c, 9.7, p[1] + 0.55, "crossing at 53 km")
    lead(c, (8.15, p[1] + 0.5), (p[0] + 0.12, p[1] + 0.06))
    words(c, 11.2, at(0, 70)[1], ["25 °C", "for each km"], colour=WRONG)
    words(c, 9.25, at(0, 91)[1], ["start of melting,", "dry mantle"], colour=DRY)
    words(c, 3.65, at(0, 76)[1], ["the real one", "bends (drawn)"], colour="mutedtext")
    q = at(10 + 1340 * (1 - math.exp(-25 * 72 / 1340)), 72)
    lead(c, (4.95, at(0, 75)[1]), (q[0] - 0.06, q[1]))
    says(c, 13.35, 0.3, "computed; the bent line is drawn")


@figure("e4-04-check-which-volcano", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="A table of three invented volcanoes. A: a crack in the sea floor, two plates part. B: a row of steep mountains beside a deep trench, much steam. C: one island in the middle of a plate.")
def which(c):
    """E4, Chapter 4, fig:fdr-check-volcano."""
    page(c, FULL, 1.5)
    table(c, 0.1, 3.7, (1.0, 12.2), 0.68, ("", "what is around it"), (
        ("A", "a crack in the sea floor, two plates part"),
        ("B", "a row of steep mountains beside a deep trench, much steam"),
        ("C", "one island in the middle of a plate"),
    ), (OLIVINE, PLAGIOCLASE, MELT))
    says(c, 13.35, 0.3, "invented")
