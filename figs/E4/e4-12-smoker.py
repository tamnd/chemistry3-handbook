"""E4, Chapter 12: the figures of the section on black smokers."""

import csv
import math
import random
from itertools import pairwise
from pathlib import Path

from _e4_01 import (
    BACK,
    FILL,
    GREY,
    LINE,
    MAIN,
    MARK,
    MELT,
    arrow,
    blob,
    dot,
    lead,
    left,
    page,
    rect,
    says,
    tint,
    words,
)
from _e4_04 import table
from _e4_vei import BRINE, DARK, GOLDEN, QUARTZ, STONE, crack, spread
from chb.figlib import FULL, figure

BOILING = Path(__file__).resolve().parents[2] / "data" / "P3" / "vapour-lines" / "extract" / "lines.csv"
BLENDE = "#5B4636"                                  # sphalerite, dark brown
SEAWATER = 1030.0                                   # kg/m3


def depth(bar):
    """Metres of sea water that press with so many bar, 1 bar of air taken away."""
    return (bar - 1) * 1e5 / (SEAWATER * 9.81)


def steam():
    """The boiling line of water as (temperature in degrees Celsius, pressure in bar), from 100 degrees to the critical point, straight between the rows in ln p and 1/T."""
    with open(BOILING, encoding="utf-8", newline="") as f:
        rows = [(float(q["T_K"]), float(q["p_bar"])) for q in csv.DictReader(f) if q["substance"] == "water"]
    rows = [*[q for q in rows if q[0] < 647], (647.096, 220.64)]
    out = []
    for k in range(int((647.096 - 373.15) * 4) + 1):
        t = 373.15 + k / 4
        for (t0, p0), (t1, p1) in pairwise(rows):
            if t0 <= t <= t1:
                out.append((t - 273.15, p0 * (p1 / p0) ** ((1 / t - 1 / t0) / (1 / t1 - 1 / t0))))
                break
    return out


@figure("e4-12-sea-floor-as-a-kettle", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="A cut through the floor of the sea. On both sides thin blue arrows go down through cracks over a wide area, from the sea at 2 degrees. They bend to the middle above a body of hot rock, where the water is about 400 degrees. From there one thick orange arrow goes up to a chimney with a black cloud.")
def kettle(c):
    """E4, Chapter 12, fig:vei-kettle."""
    page(c, FULL, 3.3)
    x0, x1, y0, floor, top = 0.3, 13.2, 1.55, 5.75, 8.0
    rect(c, x0, floor, x1, top, colour=None, width=0, fill=tint(BRINE, 0.7), layer=BACK)
    rect(c, x0, y0, x1, floor, colour=None, width=0, fill=tint(STONE, 0.62), layer=BACK)
    c.segment((x0, floor), (x1, floor), color=STONE, width=1.4)
    xc = 6.75
    hot = [(xc - 3.6, y0), (xc - 2.6, y0 + 0.75), (xc - 1.2, y0 + 1.25), (xc, y0 + 1.4), (xc + 1.2, y0 + 1.25), (xc + 2.6, y0 + 0.75), (xc + 3.6, y0)]
    c.path(hot, closed=True, color=MELT, width=1.0, fill=tint(MELT, 0.35), layer=FILL)
    words(c, xc, y0 + 0.5, "hot rock and melt")
    for s in (-1, 1):
        for far, low in ((5.9, 3.0), (4.5, 3.25), (3.1, 3.5)):
            pts = []
            for i in range(41):
                t = i / 40
                x = far - (far - 0.55) * t**2.2
                y = floor - (floor - low) * math.sin(math.pi / 2 * min(1, 1.35 * t)) ** 1.2
                pts.append((xc + s * x, y))
            c.path(pts, arrow="->", color=BRINE, width=1.3, layer=MAIN)
            c.segment((xc + s * far, floor + 0.55), (xc + s * far, floor), color=BRINE, width=1.3, layer=MAIN)
    c.path([(xc, 3.2), (xc, 5.55)], arrow="->", color=MELT, width=5.0, layer=MAIN)
    c.polygon([(xc - 0.38, floor), (xc - 0.17, floor + 0.75), (xc + 0.17, floor + 0.75), (xc + 0.38, floor)], fill=tint(BLENDE, 0.3), color=BLENDE, width=1.0, layer=MARK)
    rng = random.Random(2)
    for u, v in spread(26):
        c.circle((xc + 0.45 * v + (0.12 + 0.75 * v) * (u - 0.5) * 2, floor + 0.85 + 1.15 * v), 0.1 + 0.14 * v, fill=tint(DARK, 0.15 + 0.35 * v), color=None, width=0, layer=MAIN)
    for _ in range(26):
        x = rng.choice((-1, 1)) * rng.uniform(1.0, 6.2)
        y = rng.uniform(4.0, 5.6)
        c.path(crack((xc + x, y), (xc + x + rng.uniform(-0.25, 0.25), y - 0.4), 0.03, n=8), color=STONE, width=0.7, layer=FILL)
    words(c, 2.0, 7.35, "sea, 2 °C")
    words(c, 1.75, 2.3, ["down: slow,", "over a wide area"])
    left(c, 7.05, 4.75, ["up: fast,", "at one point"])
    left(c, 10.3, 2.3, ["near the hot rock:", "about 400 °C"])
    left(c, 0.3, 1.1, "gives up: calcium, sulfate, magnesium", colour=BRINE)
    left(c, 7.35, 1.1, "takes: iron, copper, zinc, lead, sulfide", colour=MELT)
    says(c, 13.35, 0.4, "drawn, not to scale")


@figure("e4-12-black-smoker", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A crooked chimney of dark crusts on the floor of the sea. Clear water leaves its opening. A little above, the water turns black and rises as a wide cloud that bends to the right. Words give up to 400 degrees, one to two metres in a second, sea of 2 degrees, about 2100 m deep, 213 bar.")
def smoker(c):
    """E4, Chapter 12, fig:vei-smoker."""
    page(c, FULL, 3.4)
    x0, x1 = 0.3, 8.6
    rect(c, x0, 0.95, x1, 8.4, colour=None, width=0, fill=tint("#1F4E7A", 0.62), layer=BACK)
    c.path([(x0, 0.95), (x0, 1.55), (1.6, 1.75), (2.7, 1.65), (4.0, 2.05), (5.4, 1.85), (6.6, 1.6), (x1, 1.75), (x1, 0.95)], closed=True, color=STONE, width=1.0, fill=tint(STONE, 0.3), layer=FILL)
    rng = random.Random(12)
    for u, v in spread(26):
        x = 2.2 + 4.1 * u
        c.polygon(blob(x, 1.55 + 0.5 * v * (1 - abs(u - 0.5) * 1.4), 0.26, 0.17, rng, 0.14, n=18), fill=tint(BLENDE, 0.25 + 0.3 * v), color=BLENDE, width=0.6, layer=MAIN)
    a = [(3.55, 1.8), (3.7, 2.4), (3.62, 2.9), (3.85, 3.4), (3.78, 3.95), (3.98, 4.5)]
    b = [(4.62, 4.5), (4.72, 4.0), (4.68, 3.5), (4.95, 3.0), (4.85, 2.4), (5.15, 1.8)]
    c.polygon([*a, *b], fill=tint(BLENDE, 0.2), color=BLENDE, width=1.2, layer=MARK)
    c.polygon([(4.12, 4.52), (4.08, 3.0), (4.45, 3.0), (4.48, 4.52)], fill="#E8F1F8", color=tint(BLENDE, 0.2), width=0.6, layer=MARK)
    c.polygon([(4.12, 4.5), (4.48, 4.5), (4.58, 4.98), (4.02, 4.98)], fill="#E8F1F8", color=None, width=0, layer=MARK)
    for i in range(150):
        t = (i + 0.5) / 150
        w = 0.25 + 1.15 * t
        s = 2 * ((0.618034 * i) % 1) - 1
        x = 4.3 + 1.9 * t**1.8 + w * s
        y = 5.0 + 2.95 * t + 0.25 * w * (1 - s * s) * (1 - t)
        c.circle((min(x, x1 - 0.42), min(y, 8.05)), 0.12 + 0.24 * t, fill=tint(DARK, 0.02 + 0.42 * t * (0.6 + 0.4 * abs(s))), color=None, width=0, layer=MAIN)
    for y, x, lines in ((7.3, 7.0, "black: grains of sulfide"), (4.78, 4.62, "clear in the opening"), (3.6, 4.35, "up to 400 °C, 1 to 2 m/s"), (2.75, 4.95, "chimney")):
        lead(c, (x, y), (8.95, y))
        left(c, 9.05, y, lines)
    left(c, 9.05, 6.02, ["sea of 2 °C,", "on average 2100 m deep,", "there 213 bar"])
    if round(1 + SEAWATER * 9.81 * 2100 / 1e5) != 213:
        raise ValueError("pressure")
    says(c, 13.35, 0.45, "drawn, not to scale; numbers from the sources of the text")


STEPS = ("cold sea, hot jet", "white pipe", "sulfides inside", "thick wall")


def slice_of(c, x, y, s, rings, hole):
    """A slice of a chimney: rings from outside to inside as (radius, colour, share), then the hole."""
    for r, colour, share in rings:
        c.circle((x, y), s * r, fill=tint(colour, share), color=colour, width=0.8, layer=FILL)
    c.circle((x, y), s * hole, fill=tint(MELT, 0.62), color=MELT, width=0.8, layer=MAIN)


@figure("e4-12-a-chimney-grows", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Four round slices. First, a hot jet in cold sea water. Second, a thin white ring of anhydrite around it. Third, inside the white ring a brown ring of sphalerite and a golden ring of chalcopyrite. Fourth, both sulfide rings are thicker, and the channel is narrower.")
def grows(c):
    """E4, Chapter 12, fig:vei-chimney."""
    page(c, FULL, 2.55)
    white, zinc, gold = (QUARTZ, 0.88), (BLENDE, 0.45), (GOLDEN, 0.35)
    states = (((), 1.0), (((1.22, *white),), 1.0), (((1.26, *white), (1.05, *zinc), (0.92, *gold)), 0.8), (((1.3, *white), (1.08, *zinc), (0.82, *gold)), 0.55))
    for k, (rings, hole) in enumerate(states):
        x = 1.75 + 3.32 * k
        rect(c, x - 1.55, 2.4, x + 1.55, 5.5, colour=GREY, width=0.7, fill=tint(BRINE, 0.75), layer=BACK)
        slice_of(c, x, 3.95, 1.08, rings, hole)
        words(c, x, 5.95, f"{k + 1}. {STEPS[k]}")
        if k == 0:
            words(c, x, 3.95, "hot jet")
        if k < 3:
            arrow(c, (x + 1.56, 3.95), (x + 1.77, 3.95), width=1.0)
    for x, colour, share, t in ((0.4, *white, "anhydrite"), (3.4, *zinc, "sphalerite, colder"), (7.9, *gold, "chalcopyrite, about 350 °C")):
        rect(c, x, 1.55, x + 0.35, 1.8, colour=colour, width=0.8, fill=tint(colour, share), layer=MARK)
        left(c, x + 0.5, 1.67, t)
    says(c, 13.35, 0.5, "drawn, not to scale")


@figure("e4-12-boiling-under-water", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A graph with temperature from 100 to 420 degrees to the right and depth of the sea downwards from 0 to 3200 m. The boiling line starts at zero at 100 degrees, passes 144 m at 200, 383 m at 250, 840 m at 300 and 1626 m at 350 degrees, and ends at 374 degrees and 2180 m. Below the line the water stays liquid. A point for sea water stands at 407 degrees and nearly 3000 m.")
def boiling(c):
    """E4, Chapter 12, fig:vei-boiling."""
    page(c, FULL, 3.1)
    x0, x1, y0, y1 = 1.7, 9.3, 1.0, 6.75

    def at(t, m):
        return x0 + (x1 - x0) * (t - 100) / 330, y1 - (y1 - y0) * m / 3200

    for t in (100, 200, 300, 400):
        x, _ = at(t, 0)
        c.segment((x, y1), (x, y0), color="light", width=0.6, layer=BACK)
        c.segment((x, y1 + 0.08), (x, y1), width=0.8)
        words(c, x, y1 + 0.32, str(t))
    for m in (0, 1000, 2000, 3000):
        _, y = at(100, m)
        c.segment((x0, y), (x1, y), color="light", width=0.6, layer=BACK)
        c.segment((x0 - 0.08, y), (x0, y), width=0.8)
        words(c, x0 - 0.1, y, str(m), pos="left", gap=1.5)
    c.path([(x0, y1), (x1 + 0.3, y1)], arrow="->", width=1.0)
    c.path([(x0, y1), (x0, y0 - 0.25)], arrow="->", width=1.0)
    left(c, 9.75, y1, "temperature in °C", colour="mutedtext")
    left(c, 0.3, 0.45, "depth of the sea in m", colour="mutedtext")
    line = steam()
    c.path([at(t, max(0, depth(p))) for t, p in line], color=LINE, width=2.2, layer=MAIN)
    for t, m in ((200, 144), (250, 383), (300, 840), (350, 1626)):
        p = min(line, key=lambda q, t=t: abs(q[0] - t))
        if abs(p[0] - t) > 0.6 or abs(depth(p[1]) - m) > 0.03 * m + 3:
            raise ValueError((t, p, depth(p[1])))
    x, y = at(350, 1626)
    dot(c, x, y, LINE)
    left(c, x + 0.25, y + 0.1, "350 °C: 1630 m")
    x, y = at(373.95, depth(220.64))
    c.circle((x, y), 0.12, fill="#ffffff", color=LINE, width=1.6, layer=MARK)
    left(c, x + 0.25, y, "critical point, 374 °C")
    x, y = at(407, depth(298.5))
    dot(c, x, y, BRINE, 0.11)
    left(c, x + 0.25, y, ["sea water: 407 °C,", "nearly 3000 m"], colour=BRINE)
    words(c, *at(185, 1900), "stays liquid")
    words(c, *at(318, 330), "boils")
    says(c, 13.35, 0.45, "computed from data/P3/vapour-lines")


@figure("e4-12-check-why-black", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table of three samples. Inside the opening: 350 degrees, 100 ppm of iron, all dissolved, clear, sour, much chloride. A hand above: 60 degrees, 17 ppm of iron, nearly all as grains, black. Sea beside it: 2 degrees, no iron, clear.")
def black(c):
    """E4, Chapter 12, fig:vei-check-black."""
    page(c, FULL, 1.75)
    table(c, 0.1, 4.3, (3.3, 1.7, 1.8, 3.2, 3.2), 0.75, ("sample", "in °C", "iron", "the iron is", "the water is"), (
        ("inside the opening", "350", "100 ppm", "all dissolved", "clear, sour, salty"),
        ("a hand above", "60", "17 ppm", "nearly all in grains", "black"),
        ("10 m beside", "2", "0", "", "clear"),
    ), (MELT, DARK, BRINE))
    says(c, 13.35, 0.35, "our round numbers")
