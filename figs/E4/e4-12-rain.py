"""E4, Chapter 12: the figures of the sections on rain, on the copper that is left, and on wrong ideas."""

import math
import random

from _e4_01 import (
    BACK,
    FILL,
    MAIN,
    MARK,
    RIGHT,
    arrow,
    blob,
    card,
    cross,
    dot,
    hook,
    lead,
    left,
    page,
    rect,
    says,
    tint,
    words,
)
from _e4_04 import table
from _e4_vei import (
    BRINE,
    COPPER,
    COPPER_YEARS,
    CRUST_PPM,
    DARK,
    GOLDEN,
    QUARTZ,
    RUST,
    STONE,
    area,
    crack,
    dots,
    spread,
)
from chb.figlib import FULL, figure

ALUMINIUM = "#6D7F9C"


@figure("e4-12-what-the-rain-leaves", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Two bars. The upper bar, 1000 g of average crust, has 82 g of aluminium, 56 g of iron and 862 g of all else. The lower bar, 318 g of red earth, has 238 g of gibbsite and 80 g of hematite. The aluminium in both bars is 82 g.")
def leaves(c):
    """E4, Chapter 12, fig:vei-rain-leaves."""
    page(c, FULL, 2.4)
    al, fe = CRUST_PPM["Al"] / 1000, CRUST_PPM["Fe"] / 1000
    gibbsite, hematite = al * 78.00 / 26.98, fe * 159.69 / (2 * 55.845)
    if round(al, 1) != 82.3 or round(gibbsite) != 238 or round(gibbsite + hematite) not in (318, 319):
        raise ValueError((al, gibbsite, hematite))
    x0, scale = 0.4, 12.7 / 1000

    def piece(a, b, y, h, colour, share):
        rect(c, x0 + scale * a, y, x0 + scale * b, y + h, colour=colour, width=0.9, fill=tint(colour, share), layer=MAIN)

    y = 4.35
    piece(0, al, y, 0.8, ALUMINIUM, 0.25)
    piece(al, al + fe, y, 0.8, RUST, 0.35)
    piece(al + fe, 1000, y, 0.8, STONE, 0.75)
    words(c, x0 + scale * 560, y + 0.4, "862 g of oxygen, silicon and all others")
    left(c, x0, y + 1.2, "before: 1000 g of crust, with 82 g of aluminium and 56 g of iron")
    y = 1.75
    piece(0, al, y, 0.8, ALUMINIUM, 0.25)
    piece(al, gibbsite, y, 0.8, ALUMINIUM, 0.75)
    piece(gibbsite, gibbsite + hematite, y, 0.8, RUST, 0.35)
    for a in (0, al):
        c.segment((x0 + scale * a, 2.55), (x0 + scale * a, 4.35), color=ALUMINIUM, width=0.9, dash="dashed", layer=BACK)
    left(c, x0 + 1.25, 3.45, "the same aluminium")
    words(c, x0 + scale * (al + gibbsite) / 2, y + 0.4, "gibbsite")
    left(c, x0 + scale * 318 + 0.25, y + 0.4, "after: 238 g of gibbsite and 80 g of hematite, 318 g")
    says(c, 13.35, 0.45, "computed; the dark part of the gibbsite is its aluminium")


@figure("e4-12-caught-again", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A hill cut open in three layers. Above, brown rock with rust and empty cracks. In the middle, at the line of the water table, a dark layer. Below, grey rock with yellow grains. Blue arrows carry copper from the brown rock down to the dark layer.")
def caught(c):
    """E4, Chapter 12, fig:vei-caught."""
    page(c, FULL, 3.1)
    x0, x1 = 0.3, 8.3

    def hill(x):
        return 6.35 + 0.65 * math.sin(math.pi * (x - x0) / (x1 - x0)) + 0.08 * math.sin(2.7 * x)

    def table_line(x):
        return 3.35 + 0.28 * math.sin(math.pi * (x - x0) / (x1 - x0))

    xs = [x0 + (x1 - x0) * i / 60 for i in range(61)]
    area(c, [*[(x, table_line(x)) for x in xs], *[(x, hill(x)) for x in reversed(xs)]], RUST, 0.6)
    area(c, [*[(x, table_line(x) - 0.75) for x in xs], *[(x, table_line(x)) for x in reversed(xs)]], DARK, 0.18)
    area(c, [(x0, 1.0), *[(x, table_line(x) - 0.75) for x in xs], (x1, 1.0)], STONE, 0.6)
    c.path([(x, table_line(x)) for x in xs], color=BRINE, width=2.0, dash="dashed", layer=MARK)
    rng = random.Random(9)
    for i, (u, v) in enumerate(spread(34)):
        x = x0 + 0.35 + (x1 - x0 - 0.7) * u
        y = table_line(x) + 0.45 + (hill(x) - table_line(x) - 0.9) * v
        a = rng.uniform(0, math.pi)
        c.path(crack((x - 0.16 * math.cos(a), y - 0.16 * math.sin(a)), (x + 0.16 * math.cos(a), y + 0.16 * math.sin(a)), 0.02, n=8), color=RUST, width=1.4 if i % 3 else 0.8, layer=MAIN)
    for u, v in spread(40):
        x = x0 + 0.25 + (x1 - x0 - 0.5) * u
        c.polygon(blob(x, 1.2 + (table_line(x) - 2.15) * v, 0.09, 0.07, rng, 0.2, n=16), fill=tint(GOLDEN, 0.15), color=GOLDEN, width=0.5, layer=MAIN)
    for x in (1.7, 3.4, 5.1, 6.8):
        c.path([(x, hill(x) - 0.55), (x, table_line(x) + 0.12)], arrow="->", color=BRINE, width=2.0, layer=MARK)
    for y, x, t in ((6.1, 7.7, ["brown rock,", "its copper has gone"]), (4.7, 6.9, ["sour rain water", "carries copper down"]),
                    (table_line(8.2), 8.32, "water table"), (2.95, 8.0, "dark blanket of chalcocite"), (1.8, 8.0, ["old ore with chalcopyrite,", "not reached by the rain"])):
        lead(c, (x, y), (8.65, y))
        left(c, 8.75, y, t)
    says(c, 13.35, 0.4, "drawn, not to scale")


@figure("e4-12-check-which-carrier", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="A table of four ores. P: grains of chromite touch each other in a layer. Q: sphalerite in a vein of quartz, whose drops hold cubes of salt. R: red earth with gibbsite, nothing is left that dissolves easily. S: a dark layer of chalcocite at the water table, below it rock with chalcopyrite.")
def carrier(c):
    """E4, Chapter 12, fig:vei-check-carrier."""
    page(c, FULL, 2.0)
    table(c, 0.1, 4.95, (0.9, 12.3), 0.7, ("ore", "what one finds"), (
        ("P", "grains of chromite, touching each other in a layer"),
        ("Q", "sphalerite in a vein of quartz, with cubes of salt in tiny drops"),
        ("R", "red earth with gibbsite, nothing left that dissolves easily"),
        ("S", "dark chalcocite at the water table, chalcopyrite in the rock below"),
    ), (DARK, BRINE, RUST, COPPER))
    says(c, 13.35, 0.35, "invented")


@figure("e4-12-resource-and-reserve", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A large circle, resource, with a small circle, reserve, inside it. Three green arrows go from the large circle into the small one: found and measured, the price rises, the mine works with less. Two red arrows go outwards: the price falls, the people there say no.")
def circles(c):
    """E4, Chapter 12, fig:vei-circles."""
    page(c, FULL, 3.0)
    x, y = 6.73, 4.05
    c.circle((x, y), 3.1, fill=tint(COPPER, 0.86), color=COPPER, width=1.4, layer=BACK)
    c.circle((x, y), 1.25, fill=tint(COPPER, 0.5), color=COPPER, width=1.4, layer=FILL)
    words(c, x, y, "reserve")
    words(c, x, 6.55, "resource")
    red = "#BE123C"
    for ty, sx, lines, inwards in ((5.3, -1, ["somebody finds", "and measures it"], True), (4.05, -1, ["the price rises"], True), (2.8, -1, ["a mine learns to", "work with less"], True),
                                   (4.75, 1, ["the price falls"], False), (3.35, 1, ["people who live", "there say no"], False)):
        d = ty - y
        a = (x + sx * (math.sqrt(3.1**2 - d * d) - 0.25), ty)
        b = (x + sx * (math.sqrt(1.25**2 - min(1.1, abs(d) * 0.75) ** 2) - 0.12), y + 0.75 * d)
        arrow(c, *((a, b) if inwards else (b, a)), colour=RIGHT if inwards else red, width=2.2, layer=MARK)
        if sx < 0:
            left(c, 0.3, ty, lines)
        else:
            left(c, 10.15, ty, lines)
    left(c, 0.3, 6.9, "inwards", colour=RIGHT)
    left(c, 10.15, 6.9, "outwards", colour=red)
    says(c, 13.35, 0.4, "drawn, not to scale")


@figure("e4-12-reserve-years", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two graphs over the years 2019 to 2025. Above, points for the copper reserves in million tonnes: 870, 870, 880, 890, 1000, 980, 980. Below, bars for the copper mined in each year in million tonnes: from 20.4 in 2019 to 23.0 in 2025, the last one an estimate.")
def years(c):
    """E4, Chapter 12, fig:vei-reserve-years."""
    page(c, FULL, 3.0)
    x0, x1 = 3.6, 13.1
    base, h = 1.55, 1.7
    pbase, ph = 4.35, 2.4
    left(c, 0.3, pbase + 1.35, ["reserves,", "million tonnes"], colour="mutedtext")
    left(c, 0.3, base + 0.9, ["mined in the year,", "million tonnes"], colour="mutedtext")
    c.segment((x0, base), (x1, base), color="ink", width=1.0)
    c.segment((x0, pbase), (x1, pbase), color="ink", width=1.0)
    rows = [(int(r["year"]), float(r["reserves_Mt"]), float(r["mined_Mt"]), r["mined_is"]) for r in COPPER_YEARS]
    if [r[1] for r in rows] != [870, 870, 880, 890, 1000, 980, 980]:
        raise ValueError(rows)
    pts = []
    for k, (year, res, mined, how) in enumerate(rows):
        x = x0 + (x1 - x0) * (k + 0.5) / 7
        top = base + h * mined / 25
        rect(c, x - 0.42, base, x + 0.42, top, colour=COPPER, width=1.0, fill=tint(COPPER, 0.75 if "estim" in how else 0.45), dash="dashed" if "estim" in how else "solid")
        words(c, x, base + 0.75, f"{mined:.1f}")
        words(c, x, base - 0.32, str(year))
        p = (x, pbase + ph * res / 1200)
        pts.append(p)
        c.segment((x, pbase), p, color="light", width=1.0, layer=BACK)
        dot(c, *p, BRINE, 0.11)
        words(c, x, p[1] + 0.38, f"{res:.0f}")
    c.path(pts, color=BRINE, width=1.0, dash="dashed", layer=BACK)
    says(c, 13.35, 0.45, "counted by the U.S. Geological Survey; the last bar is an estimate")


@figure("e4-12-error-more-metal-was-made", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two cards. Left, crossed out: a white vein with more and more brown dots, as if metal grew there. Right, with a hook: the same vein with the rock around it. Close to the vein the dots of metal are missing in a wide pale field, and just as many lie in the vein.")
def error(c):
    """E4, Chapter 12, fig:vei-error-made."""
    page(c, FULL, 2.7)
    for k, head in enumerate(("the metal grew in the vein", "the metal was collected")):
        x0 = 0.1 + 6.72 * k
        x1 = x0 + 6.5
        card(c, x0, 1.0, x1, 6.75, share=0.965)
        words(c, x0 + 3.05, 6.35, head)
        (hook if k else cross)(c, x1 - 0.4, 6.35)
        a, b, y0, y1 = x0 + 0.3, x1 - 0.3, 1.95, 5.95
        mid = (a + b) / 2
        rect(c, a, y0, b, y1, colour=STONE, width=0.8, fill=tint(STONE, 0.65), layer=BACK)
        vein = crack((mid, y0), (mid + 0.05, y1), 0.12)
        if k:
            c.path([(x - 1.9, y) for x, y in vein] + [(x + 1.9, y) for x, y in reversed(vein)], closed=True, color=None, width=0, fill=tint(STONE, 0.85), layer=BACK)
        c.path([(x - 0.3, y) for x, y in vein] + [(x + 0.3, y) for x, y in reversed(vein)], closed=True, color=QUARTZ, width=0.9, fill="#F9F9FB", layer=FILL)
        rock = [(a + 0.12 + (b - a - 0.24) * u, y0 + 0.12 + (y1 - y0 - 0.24) * v) for u, v in spread(90)]
        near = [p for p in rock if 0.36 < abs(p[0] - mid) < 2.0]
        inside = [p for p in rock if abs(p[0] - mid) <= 0.36]
        far = [p for p in rock if abs(p[0] - mid) >= 2.0]
        dots(c, far if k else [p for p in far + near if abs(p[0] - mid) > 0.5], COPPER, 0.055)
        n = len(near) + len(inside) if k else 44
        cols = 4
        dots(c, [(vein[min(24, int(24 * (i // cols + 0.5) / math.ceil(n / cols)))][0] + 0.13 * (i % cols - 1.5), y0 + (y1 - y0) * (i // cols + 0.5) / math.ceil(n / cols)) for i in range(n)], COPPER, 0.055)
        words(c, x0 + 3.25, 1.45, "missing around it, found in it" if k else "nothing is missing around it")
    says(c, 13.35, 0.4, "drawn, not to scale")
