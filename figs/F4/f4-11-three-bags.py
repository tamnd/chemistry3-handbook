"""F4, Chapter 11, fig:han-three-bags. The activity: four slips, three bags, and what guessing alone gives with five people."""

import math
from math import comb

import numpy as np
from _f4_11 import note, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"
P = [comb(5, k) * 2 ** (5 - k) / 3**5 for k in range(6)]
assert [round(100 * p) for p in P] == [13, 33, 33, 16, 4, 0] and round(100 * sum(P[4:]), 1) == 4.5 and round(1000 * P[5]) == 4
MINT, SEED, PAPER = "#5B8F47", "#8A6A3B", "#D9BE94"


def grain(c, p, a, b, deg, fill):
    """A leaf or a seed: an ellipse with its long side at the angle deg."""
    t, w = np.linspace(0, 2 * math.pi, 40, endpoint=False), math.radians(deg)
    c.path([(p[0] + a * math.cos(u) * math.cos(w) - b * math.sin(u) * math.sin(w), p[1] + a * math.cos(u) * math.sin(w) + b * math.sin(u) * math.cos(w))
            for u in t], closed=True, fill=fill, color="ink", width=0.4)


def bag(c, x, y, what):
    """A paper bag folded shut, with a window that shows what the people do not see."""
    c.path([(x - 0.75, y), (x + 0.75, y), (x + 0.75, y + 1.9), (x - 0.75, y + 1.9)], closed=True, fill=PAPER, color="ink", width=0.8)
    c.path([(x - 0.75, y + 1.55), (x + 0.75, y + 1.55)], color="ink", width=0.6)
    c.path([(x - 0.75, y + 1.9), (x + 0.75, y + 1.9), (x + 0.75, y + 1.55), (x - 0.75, y + 1.55)], closed=True, fill="#C9AB7C", color="ink", width=0.8)
    c.circle((x, y + 0.75), 0.5, n=48, fill="white", color="muted", width=0.7, dash="dashed")
    if what == "mint":
        for p, a in (((x - 0.16, y + 0.7), 60), ((x + 0.16, y + 0.8), 115), ((x, y + 0.55), 5)):
            grain(c, p, 0.24, 0.1, a, MINT)
    else:
        for p, a in (((x - 0.2, y + 0.85), 30), ((x + 0.15, y + 0.95), 100), ((x + 0.2, y + 0.6), 150), ((x - 0.12, y + 0.55), 80), ((x + 0.0, y + 0.76), 10)):
            grain(c, p, 0.14, 0.05, a, SEED)


@figure("f4-11-three-bags", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Left: three closed paper bags in a row. Round windows show what the people do not see: seeds, leaves, seeds. The one in the "
            "middle is the odd one. Right: bars for the number of right answers of five people who only guess: 0 has 13 percent, 1 and 2 have 33, "
            "3 has 16, 4 has 4, and 5 has less than 1.")
def three_bags(c):
    page(c, FULL, 2.1)
    for x, what in ((1.05, "seed"), (3.0, "mint"), (4.95, "seed")):
        bag(c, x, 1.75, what)
    c.arrow((3.0, 1.05), (3.0, 1.65), color="accent", width=1.4)
    note(c, (3.0, 0.7), "the odd one", "accent")

    def x(k):
        return 8.0 + 0.95 * k

    for k, p in enumerate(P):
        c.path([(x(k) - 0.32, 1.35), (x(k) + 0.32, 1.35), (x(k) + 0.32, 1.35 + 8 * p), (x(k) - 0.32, 1.35 + 8 * p)], closed=True,
               fill=tint("accent", 0.65) if k < 4 else "accent", color="accent", width=0.5)
        c.text((x(k), 1.68 + 8 * p), rf"{100 * p:.0f}\%" if k < 5 else r"0.4\%")
        c.text((x(k), 1.03), str(k))
    c.segment((x(-0.5), 1.35), (x(5.5), 1.35), width=0.8)
    note(c, (x(2.5), 0.45), "right answers of five, by guessing")
