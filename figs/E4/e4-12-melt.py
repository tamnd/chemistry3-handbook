"""E4, Chapter 12: the figures of the section on ores out of a melt."""

import math
import random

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
    lead,
    left,
    page,
    plot,
    rect,
    says,
    tint,
    words,
)
from _e4_04 import table
from _e4_vei import BRINE, DARK, GOLDEN, GRANITE, QUARTZ, STONE, dots, spread
from chb.figlib import FULL, figure


@figure("e4-12-layers-of-chromite", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Left, a wide chamber cut open: orange melt above, and on its floor grey layers with three thin black layers between them. Right, a round lens on a black layer: black grains with corners touch each other, and pale minerals fill the gaps.")
def chromite(c):
    """E4, Chapter 12, fig:vei-chromite."""
    page(c, FULL, 2.8)
    x0, x1, base, top = 0.3, 7.3, 1.3, 6.3
    rect(c, x0, base, x1, top, colour=STONE, width=0.8, fill=tint(STONE, 0.6), layer=BACK)

    def floor(t):
        return 1.75 + 0.55 * (2 * t - 1) ** 2

    def roof(t):
        return 5.75 - 0.45 * (2 * t - 1) ** 2

    a, b = x0 + 0.45, x1 - 0.45
    ts = [i / 60 for i in range(61)]
    c.path([*[(a + (b - a) * t, floor(t)) for t in ts], *[(a + (b - a) * t, roof(t)) for t in reversed(ts)]], closed=True, color=MELT, width=1.2, fill=tint(MELT, 0.45), layer=FILL)
    h = 0.0
    for thick, colour, share in ((0.42, QUARTZ, 0.55), (0.14, DARK, 0.05), (0.34, QUARTZ, 0.45), (0.14, DARK, 0.05), (0.38, QUARTZ, 0.55), (0.14, DARK, 0.05), (0.3, QUARTZ, 0.45)):
        c.path([*[(a + (b - a) * t, floor(t) + h) for t in ts], *[(a + (b - a) * t, floor(t) + h + thick) for t in reversed(ts)]],
               closed=True, color=colour, width=0.3, fill=tint(colour, share), layer=MAIN)
        h += thick
    words(c, 3.8, 4.7, "melt")
    words(c, 3.8, 6.65, "chamber, cut open")
    cx, cy, r = 10.8, 3.8, 2.3
    c.circle((cx, cy), r, fill="#F1ECE2", color=LINE, width=1.8, layer=BACK)
    rng = random.Random(5)
    step = 0.62
    for i in range(-5, 6):
        for j in range(-5, 6):
            x, y = cx + step * (i + 0.5 * (j % 2)), cy + step * 0.87 * j
            s = 0.345
            if math.hypot(x - cx, y - cy) + s > r - 0.03:
                continue
            t = rng.uniform(0, 1)
            pts = [(x + s * rng.uniform(0.86, 1.04) * math.cos(t + 2 * math.pi * k / 7), y + s * rng.uniform(0.86, 1.04) * math.sin(t + 2 * math.pi * k / 7)) for k in range(7)]
            c.polygon(pts, fill=tint(DARK, 0.08), color="#111318", width=0.5, layer=MAIN)
    c.circle((4.85, floor(0.67) + 0.97), 0.2, fill=None, color=LINE, width=1.4, layer=MARK)
    c.segment((4.98, floor(0.67) + 1.13), (cx - 1.0, cy + 2.07), color=LINE, width=0.8, layer=MARK)
    c.segment((4.98, floor(0.67) + 0.82), (cx - 1.6, cy - 1.65), color=LINE, width=0.8, layer=MARK)
    words(c, cx, 6.65, "a black layer through a lens")
    words(c, cx, 1.02, "black: chromite, pale: other minerals")
    words(c, 3.8, 0.85, "floor of crystals")
    says(c, 13.35, 0.35, "drawn, not to scale")


@figure("e4-12-sulfide-drops", size=(FULL, 3.0), aspect="auto", kind="particles",
        alt="A flow of melt with green dots of nickel, cut open. At the top many dots lie free in the melt. Yellow drops sink, and each holds many green dots. At the bottom are three layers: single drops between crystals, then crystals in a net of sulfide, then solid sulfide with many dots.")
def drops(c):
    """E4, Chapter 12, fig:vei-drops."""
    page(c, FULL, 3.0)
    x0, x1, y0, y1 = 0.3, 8.6, 0.95, 7.2
    green = "#0F7A4D"
    rng = random.Random(3)
    rect(c, x0, y0, x1, y1, colour=MELT, width=1.0, fill=tint(MELT, 0.75), layer=BACK)
    rect(c, x0, y0, x1, y0 + 0.75, colour=GOLDEN, width=0.6, fill=tint(GOLDEN, 0.45), layer=FILL)
    rect(c, x0, y0 + 0.75, x1, y0 + 1.65, colour=GOLDEN, width=0.6, fill=tint(GOLDEN, 0.45), layer=FILL)
    n = 0
    for j in range(2):
        for i in range(17):
            x, y = x0 + 0.27 + 0.475 * i + 0.12 * (j % 2), y0 + 0.98 + 0.43 * j
            c.polygon(blob(x, y, 0.2, 0.17, rng, 0.07), fill=tint("#5E7D4A", 0.5), color="#5E7D4A", width=0.6, layer=MAIN)
    for j in range(2):
        for i in range(16):
            x, y = x0 + 0.32 + 0.51 * i + 0.1 * (j % 2), y0 + 1.88 + 0.42 * j
            if (i + 2 * j) % 5 == 2:
                c.circle((x, y), 0.16, fill=tint(GOLDEN, 0.45), color=GOLDEN, width=0.7, layer=MAIN)
                dots(c, [(x - 0.05, y + 0.04), (x + 0.06, y - 0.04)], green, 0.032)
            else:
                c.polygon(blob(x, y, 0.2, 0.17, rng, 0.07), fill=tint("#5E7D4A", 0.5), color="#5E7D4A", width=0.6, layer=MAIN)
    dots(c, [(x0 + 0.2 + 0.36 * i + 0.18 * (j % 2), y0 + 0.17 + 0.2 * j) for j in range(3) for i in range(22)], green, 0.035)
    falling = ((1.3, 5.8, 0.3, 5), (3.6, 5.0, 0.36, 9), (6.0, 5.9, 0.28, 4), (7.7, 4.6, 0.38, 11), (2.0, 3.95, 0.42, 14), (5.4, 4.05, 0.42, 14))
    for x, y, r, k in falling:
        c.circle((x, y), r, fill=tint(GOLDEN, 0.45), color=GOLDEN, width=1.0, layer=MAIN)
        dots(c, [(x + 0.78 * r * math.sqrt((i + 0.5) / k) * math.cos(2.39996 * i), y + 0.78 * r * math.sqrt((i + 0.5) / k) * math.sin(2.39996 * i)) for i in range(k)], green, 0.038)
        arrow(c, (x, y - r - 0.05), (x, y - r - 0.42), width=1.0)
    for u, v in spread(60, 0.31):
        x, y = x0 + 0.12 + (x1 - x0 - 0.24) * u, 3.85 + 3.2 * v
        near = min(math.hypot(x - p[0], y - p[1]) - p[2] for p in falling)
        if near > 0.12 and not any(abs(x - p[0]) < 0.12 and -0.55 < y - p[1] + p[2] < 0 for p in falling) and n < 40:
            dots(c, [(x, y)], green, 0.038)
            n += 1
    for y, t in ((6.6, "melt, with a little nickel"), (5.0, "drops of sulfide collect it"), (y0 + 2.1, "single drops"), (y0 + 1.2, "net of sulfide"), (y0 + 0.38, "solid sulfide")):
        lead(c, (x1 + 0.05, y), (x1 + 0.35, y))
        left(c, x1 + 0.45, y, t)
    c.circle((x1 + 0.6, 5.85), 0.06, fill=green, color=green, width=0.3, layer=MARK)
    left(c, x1 + 0.85, 5.85, "nickel")
    says(c, 13.35, 0.4, "drawn, not to scale; the dots are not counted")


@figure("e4-12-last-water-of-a-granite", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph of the content of the rest of the melt compared with the start, against the share still melt from 100 to 5 percent. For D 0 the curve goes up to 20 times, for D 0.5 to 4.5 times, for D 5 it falls to nearly nothing after half of the melt is gone. At 10 percent the curves stand at 10, 3.2 and 0.0001.")
def last(c):
    """E4, Chapter 12, fig:vei-last."""
    page(c, FULL, 2.9)
    x0, x1, y0, y1 = 1.5, 9.2, 1.55, 6.45
    at = plot(c, (x0, y0, x1, y1), (0, 100), (0, 20), (), (0, 5, 10, 15, 20), "", "", grid=True)

    def place(share, w):
        return at(100 - share, w)

    for s in (100, 80, 60, 40, 20, 5):
        x, _ = place(s, 0)
        c.segment((x, y0 - 0.08), (x, y0), width=0.8)
        words(c, x, y0 - 0.32, str(s))
    words(c, (x0 + x1) / 2, y0 - 0.8, "percent still melt", colour="mutedtext")
    left(c, 0.75, y1 + 0.6, "times the start", colour="mutedtext")
    for d, colour in ((0.0, BRINE), (0.5, GREY), (5.0, MELT)):
        shares = [100 - 0.25 * i for i in range(381)]
        c.path([place(s, (s / 100) ** (d - 1)) for s in shares], color=colour, width=2.2, layer=MAIN)
        x, y = place(10, 0.1 ** (d - 1))
        c.polygon([(x - 0.08, y - 0.08), (x + 0.08, y - 0.08), (x + 0.08, y + 0.08), (x - 0.08, y + 0.08)], fill=colour, color=colour, width=0.5, layer=MARK)
    c.segment(place(10, 0), place(10, 20), color=GREY, width=0.8, dash="dashed", layer=BACK)
    for y, colour, a, b in ((5.6, BRINE, "D = 0", "at 10 percent: 10"), (4.05, GREY, "D = 0.5", "at 10 percent: 3.2"), (2.5, MELT, "D = 5", "at 10 percent: 0.0001")):
        c.segment((9.65, y), (10.05, y), color=colour, width=2.2)
        left(c, 10.15, y, a)
        left(c, 9.65, y - 0.5, b)
    says(c, 13.35, 0.35, "model")


@figure("e4-12-check-first-or-last", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A table of four elements with the partition coefficient D between crystal and melt. Chromium 5. Nickel 3, and 300 between sulfide drops and melt. Tin 0.2. Lithium 0.1.")
def check(c):
    """E4, Chapter 12, fig:vei-check-first."""
    page(c, FULL, 1.95)
    table(c, 0.1, 4.8, (4.0, 4.6, 4.6), 0.68, ("element", "D, crystal and melt", "D, sulfide drop and melt"), (
        ("chromium", "5", "not known here"),
        ("nickel", "3", "300"),
        ("tin", "0.2", "not known here"),
        ("lithium", "0.1", "not known here"),
    ), (DARK, "#0F7A4D", GREY, GRANITE))
    says(c, 13.35, 0.3, "our round numbers, only for this check")
