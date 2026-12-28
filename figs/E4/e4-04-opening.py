"""E4, Chapter 4: the two opening figures and the figures of the section on the solid mantle."""

import math
import random

from _e4_01 import (
    AIR,
    BACK,
    CORE,
    CRUST,
    EARTH,
    FILL,
    GREY,
    INNER,
    IRON,
    LINE,
    MAIN,
    MARK,
    MELT,
    STONE,
    WRONG,
    arrow,
    blob,
    cross,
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
from _e4_04 import (
    OLIVINE,
    PYROXENE,
    WATER,
    disc,
    drops,
    grain,
    half,
    table,
    wet_rock,
)
from chb.figlib import FULL, figure


@figure("e4-04-opening-a-ridge-cut-open", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A ridge in the ocean, cut open. Under the blue sea a thin brown crust, highest in the middle. Below it the green solid mantle, with arrows upwards. Under the ridge a pale triangle with orange dots: here a small part melts. Two arrows show the plates moving apart.")
def opening(c):
    """E4, Chapter 4, fig:fdr-opening."""
    page(c, FULL, 3.0)
    mid, x0, x1, y0 = 6.73, 0.1, 13.35, 0.85

    def floor(x):
        return 6.35 - 0.95 * (1 - math.exp(-abs(x - mid) / 2.6))

    xs = [x0 + (x1 - x0) * i / 100 for i in range(101)]
    rect(c, x0, 5.0, x1, 7.35, colour=None, width=0, fill=tint(WATER, 0.72), layer=BACK)
    c.path([(x0, y0), *[(x, floor(x)) for x in xs], (x1, y0)], closed=True, color=None, width=0, fill=tint(OLIVINE, 0.55), layer=FILL)
    c.path([*[(x, floor(x)) for x in xs], *[(x, floor(x) - 0.32) for x in reversed(xs)]], closed=True, color=CRUST, width=0.8, fill=tint(CRUST, 0.25), layer=MAIN)
    top, low, wide = (mid, floor(mid) - 0.34), 2.55, 3.4
    c.path([top, (mid - wide, low), (mid + wide, low)], closed=True, color=MELT, width=0.8, fill=tint(MELT, 0.74), layer=FILL, dash="dashed")
    rng, spots = random.Random(4), []
    while len(spots) < 95:
        y = low + 0.12 + (top[1] - low - 0.4) * rng.random()
        half = wide * (top[1] - y) / (top[1] - low) - 0.16
        x = mid + rng.uniform(-half, half)
        if 2.98 < y < 3.62 and abs(x - mid) < 2.15:
            continue
        if all(math.hypot(x - a, y - b) > 0.24 for a, b in spots):
            spots.append((x, y))
    drops(c, spots, 0.06)
    words(c, mid, 3.3, "here a small part melts")
    left(c, 0.5, 6.7, "sea", colour=AIR)
    words(c, 11.35, 6.55, "crust, about 7 km")
    lead(c, (11.35, 6.33), (11.35, floor(11.35) - 0.12))
    for s in (-1, 1):
        arrow(c, (mid + s * 3.6, 4.55), (mid + s * 5.6, 4.55), width=2.4)
        words(c, mid + s * 4.6, 4.15, "plate")
        arrow(c, (mid + s * 1.75, 1.6), (mid + s * 1.75, 2.35), colour=OLIVINE, width=2.6)
        arrow(c, (mid + s * 4.3, 1.6), (mid + s * 4.3, 2.35), colour=OLIVINE, width=2.6)
    words(c, mid, 1.25, "mantle, solid, rising")
    says(c, 13.35, 0.4, "drawn, not to scale")


@figure("e4-04-three-views-first-melt", size=(FULL, 2.65), aspect="auto", kind="drawing",
        alt="Three views. Left, what you see: a dark stone with green grains. In the middle, under the microscope: green and brown crystals with orange melt in the corners between them. Right, what we write: a lever with the rock at its pivot, crystals and melt at its ends, and F is the arm to the crystals divided by the whole length.")
def views(c):
    """E4, Chapter 4, fig:fdr-three-views."""
    page(c, FULL, 2.65)
    for x, t in ((2.2, "what you see"), (6.73, "under the microscope"), (11.25, "what we write")):
        words(c, x, 6.35, t, colour="mutedtext")
    rng = random.Random(8)
    c.path(blob(2.2, 3.75, 1.75, 1.7, rng, 0.07), closed=True, color=LINE, width=1.4, fill=tint("#4B4A48", 0.3), layer=BACK)
    spots = []
    while len(spots) < 26:
        a, r = rng.uniform(0, 6.283), 1.45 * math.sqrt(rng.random())
        p = (2.2 + r * math.cos(a), 3.75 + r * math.sin(a))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 0.42 for q in spots):
            spots.append(p)
            c.path(blob(*p, rng.uniform(0.11, 0.2), rng.uniform(0.1, 0.17), rng, 0.18, 20), closed=True, color=OLIVINE, width=0.6, fill=tint(OLIVINE, 0.3), layer=FILL)
    words(c, 2.2, 1.55, "a stone with green grains")
    wet_rock(c, disc(6.73, 3.75, 1.85), 0.98, 5, wet=0.24, other=PYROXENE, part=0.3)
    c.circle((6.73, 3.75), 1.85, color=LINE, width=1.6, layer=MARK)
    words(c, 5.75, 1.3, "crystal")
    lead(c, (5.75, 1.5), (5.85, 2.45))
    words(c, 7.75, 1.3, "melt", colour=MELT)
    lead(c, (7.75, 1.5), (7.7, 2.42))
    a, p, b, y = 9.35, 10.35, 13.0, 3.9
    c.segment((a, y), (b, y), width=2.4)
    c.polygon([(p, y), (p - 0.25, y - 0.45), (p + 0.25, y - 0.45)], fill=tint(STONE, 0.3), color=LINE, width=1.0, layer=MAIN)
    words(c, p, y - 0.75, "rock")
    c.circle((a, y), 0.17, fill=OLIVINE, color=OLIVINE, width=0.6, layer=MARK)
    c.circle((b, y), 0.17, fill=MELT, color=MELT, width=0.6, layer=MARK)
    left(c, 9.15, y + 0.5, "crystals", colour=OLIVINE)
    words(c, 12.85, y + 0.5, "melt", colour=MELT)
    c.text((11.25, 1.95), r"$F = \dfrac{\mbox{arm to the crystals}}{\mbox{whole length}}$")
    says(c, 13.35, 0.4, "drawn, not to scale")


@figure("e4-04-waves-say-solid", size=(FULL, 3.25), aspect="auto", kind="drawing",
        alt="The Earth cut in two. A thick black line at the outside is the crust. Then the green mantle, solid, 2890 km deep, the violet outer core, liquid, and a small inner core. A red wave with small arrows to both sides runs through the mantle and stops at the outer core.")
def waves(c):
    """E4, Chapter 4, fig:fdr-waves."""
    page(c, FULL, 3.25)
    x, y, r = 4.1, 4.25, 3.6
    planet(c, x, y, r, CORE / EARTH, INNER / EARTH, edge=LINE, outline=1.0)
    c.circle((x, y), r + 0.06, color="ink", width=5.0, layer=MAIN)
    p, q = (x + r * math.cos(0.87), y + r * math.sin(0.87)), (x + 0.5464 * r * math.cos(0.2), y + 0.5464 * r * math.sin(0.2))
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    c.path([(p[0] + u[0] * d * i / 160 - u[1] * 0.17 * math.sin(i / 160 * 2 * math.pi * 4), p[1] + u[1] * d * i / 160 + u[0] * 0.17 * math.sin(i / 160 * 2 * math.pi * 4)) for i in range(161)],
           color=WRONG, width=2.2, layer=MARK)
    for t in (0.3, 0.7):
        m = (p[0] + u[0] * d * t, p[1] + u[1] * d * t)
        c.path([(m[0] + u[1] * 0.45, m[1] - u[0] * 0.45), (m[0] - u[1] * 0.45, m[1] + u[0] * 0.45)], arrow="<->", color=WRONG, width=1.0, layer=MARK)
    cross(c, *q, 0.14)
    words(c, x - 0.9, y + 2.55, "mantle, solid")
    words(c, x - 0.05, y + 1.1, "outer core, liquid", colour=IRON)
    a = x - r + 0.02, x - 0.5464 * r
    c.path([(a[0], y), (a[1], y)], arrow="<->", width=1.0, layer=MARK)
    words(c, sum(a) / 2, y + 0.3, "2890 km")
    for ly, t, goal, colour in ((7.0, ["crust, drawn too thick"], (x + r * math.cos(0.72), y + r * math.sin(0.72)), "ink"),
                                (4.95, ["S wave ends here"], (q[0] + 0.12, q[1]), WRONG),
                                (3.6, ["inner core"], (x + 0.35, y - 0.15), IRON)):
        left(c, 8.6, ly, t, colour=colour)
        lead(c, (8.5, ly), goal)
    says(c, 13.35, 0.4, "drawn after an encyclopedia, not to scale")


@figure("e4-04-solid-that-flows", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Nine grains in three rows. Before, they are about as wide as they are high. After two million years they are longer and thinner, with the same areas, and still all touch. In the inset a grain is pressed from above and below, and atoms move from the pressed sides to the free sides.")
def creep(c):
    """E4, Chapter 4, fig:fdr-creep."""
    page(c, FULL, 2.6)
    s, x0, y0, k = 2.9, 0.35, 2.3, 1.5
    rng = random.Random(12)
    seeds = [(s * (i + 0.5) / 3 + rng.uniform(-0.13, 0.13), s * (j + 0.5) / 3 + rng.uniform(-0.13, 0.13)) for j in range(3) for i in range(3)]
    shade = (0.35, 0.6, 0.45, 0.7, 0.4, 0.55, 0.5, 0.3, 0.65)
    for n, p in enumerate(seeds):
        poly = [(0, 0), (s, 0), (s, s), (0, s)]
        for q in seeds:
            if q is not p:
                poly = half(poly, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), (q[0] - p[0], q[1] - p[1]))
        grain(c, [(x0 + a, y0 + b) for a, b in poly], OLIVINE, shade[n], 1.0)
        grain(c, [(4.45 + a * k, y0 + s / 2 + (b - s / 2) / k) for a, b in poly], OLIVINE, shade[n], 1.0)
    arrow(c, (3.45, y0 + s / 2), (4.25, y0 + s / 2), width=2.0)
    for x, w, h in ((x0, s, s), (4.45, s * k, s / k)):
        for t in (0.25, 0.75):
            top = y0 + s / 2 + h / 2
            arrow(c, (x + w * t, top + 0.6), (x + w * t, top + 0.08), colour=WRONG, width=1.8)
            arrow(c, (x + w * t, 2 * y0 + s - top - 0.6), (x + w * t, 2 * y0 + s - top - 0.08), colour=WRONG, width=1.8)
    words(c, x0 + s / 2, 1.25, "before")
    words(c, 4.45 + s * k / 2, 1.25, "after two million years")
    words(c, 4.45 + s * k / 2, 6.0, "the rock moves 5 cm in a year", colour="mutedtext")
    c.rounded_rect(9.35, 1.0, 13.35, 6.4, 0.15, color=GREY, width=0.9, fill="#ffffff", layer=BACK)
    words(c, 11.35, 6.05, "one grain")
    cols, rows, d = 7, 5, 0.34
    gx, gy = 11.35 - d * (cols - 1) / 2, 3.65 - d * (rows - 1) / 2
    for i in range(cols):
        for j in range(rows):
            gone = j in (0, rows - 1) and i in (2, 4)
            c.circle((gx + d * i, gy + d * j), 0.13, fill="#ffffff" if gone else tint(OLIVINE, 0.35), color=OLIVINE, width=0.8, layer=FILL, dash="dotted" if gone else "solid")
    for sx in (-1, 1):
        x = 11.35 + sx * d * ((cols - 1) / 2 + 1)
        for sy in (-1, 1):
            c.circle((x, 3.65 + sy * d / 2), 0.13, fill=MELT, color=MELT, width=0.8, layer=MAIN)
            a, b = (11.35 + sx * d, 3.65 + sy * (d * 2 + 0.17)), (x + sx * 0.03, 3.65 + sy * (d / 2 + 0.2))
            c.path([a, (a[0] + sx * 0.12, a[1] + sy * 0.28), (x - sx * 0.2, a[1] + sy * 0.25), (x + sx * 0.02, a[1] - sy * 0.1), b], arrow="->", color=LINE, width=1.3, layer=MARK, smooth=True)
    for sy in (-1, 1):
        arrow(c, (11.35, 3.65 + sy * 1.65), (11.35, 3.65 + sy * 1.0), colour=WRONG, width=2.2)
    words(c, 11.35, 5.55, "pressed side", colour=WRONG)
    words(c, 11.35, 1.75, "pressed side", colour=WRONG)
    words(c, 12.95, 5.15, "free", colour="ink")
    lead(c, (12.95, 4.95), (12.86, 3.98))
    words(c, 9.75, 5.15, "free", colour="ink")
    lead(c, (9.75, 4.95), (9.85, 3.98))
    says(c, 13.35, 0.4, "drawn")


@figure("e4-04-four-minerals-of-the-mantle", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Bars from 0 to 100 percent of the rock. Olivine 40 to 90, our example 57. Pyroxene without calcium 5 to 55, example 28. Pyroxene with calcium 5 to 55, example 15. The fourth is one mineral with aluminium, plagioclase, spinel or garnet, and it is small.")
def minerals(c):
    """E4, Chapter 4, fig:fdr-minerals."""
    page(c, FULL, 2.4)
    x0, unit, y0 = 4.6, 0.084, 1.75

    def x(v):
        return x0 + v * unit

    for v in range(0, 101, 20):
        c.segment((x(v), 2.7), (x(v), 5.65), color="light", width=0.6, layer=BACK)
        c.segment((x(v), y0 - 0.08), (x(v), y0), width=0.8)
        words(c, x(v), y0 - 0.32, str(v))
    c.segment((x0, y0), (x(100), y0), width=1.0)
    c.segment((x0, y0), (x0, 5.65), width=1.0)
    words(c, x(50), y0 - 0.8, "percent of the rock", colour="mutedtext")
    for i, (t, a, b, v, colour) in enumerate((("olivine", 40, 90, 57, OLIVINE), ("pyroxene without calcium", 5, 55, 28, PYROXENE), ("pyroxene with calcium", 5, 55, 15, "#B07A3C"))):
        y = 5.2 - 0.95 * i
        c.text((x0 - 0.2, y), r"\strut " + t, pos="left", gap=0)
        rect(c, x(a), y - 0.24, x(b), y + 0.24, colour=colour, width=0.9, fill=tint(colour, 0.65), layer=FILL)
        dot(c, x(v), y, r=0.12)
        words(c, x(v) + 0.4, y, str(v))
    c.text((x0 - 0.2, 2.3), r"\strut one mineral with aluminium", pos="left", gap=0)
    left(c, x0 + 0.2, 2.3, "plagioclase, spinel or garnet: small")
    rect(c, 0.15, 0.24, 0.75, 0.56, colour=GREY, width=0.9, fill=tint(GREY, 0.65), layer=FILL)
    left(c, 0.9, 0.4, "range of a lherzolite")
    dot(c, 4.9, 0.4, r=0.12)
    left(c, 5.15, 0.4, "our example")
    says(c, 13.35, 0.4, "our example; ranges from an encyclopedia")


@figure("e4-04-check-solid-or-melt", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="A table of three invented materials. A: P waves go through, S waves stop, nothing else is known. B: both go through, nothing flowed during one day. C: both go through, its shape changes within thousands of years.")
def check(c):
    """E4, Chapter 4, fig:fdr-check-solid."""
    page(c, FULL, 1.6)
    table(c, 0.1, 3.95, (1.0, 2.6, 2.6, 7.05), 0.74, ("", "P waves", "S waves", "what somebody saw"),
          (("A", "go through", "stop", "nothing else is known"), ("B", "go through", "go through", "nothing flowed during one day"),
           ("C", "go through", "go through", "its shape changes within thousands of years")), ("#C98B2B", "#4F86C6", "#5B8C2A"))
    says(c, 13.35, 0.4, "invented")

