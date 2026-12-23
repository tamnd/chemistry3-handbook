"""A1, Chapter 2, fig:sep-twin. Two equal portions go through the same steps, and one of them gets a known addition at the start."""

import numpy as np
from _a1_02 import ANALYTE, STRUT, TITRANT, WATER, W, box, cup, dot, go, grain, page

from chb.figlib import FULL, figure

H = 2.85
NATIVE, ADDED, KEEP = 10, 10, 0.9
assert round(NATIVE * KEEP) == 9 and round(ADDED * KEEP) == 9
STEPS = ("dissolve", "filter", "wash")


@figure("a1-02-known-addition-twin", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two rows. Above, a portion with ten full dots goes through dissolve, filter and wash, and nine dots arrive. Below, an equal portion gets ten rings as a known addition "
            "before the first step, goes through the same three steps, and nine dots and nine rings arrive.")
def twin(c):
    page(c, FULL, H)
    rng = np.random.default_rng(12)
    for row, y in enumerate((5.1, 2.0)):
        grain(c, 1.35, y, 0.95, np.random.default_rng(5), width=1.0)
        for k in range(NATIVE):
            a = 2 * np.pi * k / 7
            dot(c, 1.35 + (0.55 * np.cos(a) if k < 7 else 0.2 * np.cos(2.1 * k)), y + (0.55 * np.sin(a) if k < 7 else 0.2 * np.sin(2.1 * k)))
        for i, name in enumerate(STEPS):
            x = 5.35 + 1.95 * i
            box(c, x - 0.8, y - 0.42, x + 0.8, y + 0.42, fill="#F1F5F9", color="#64748B", width=1.0)
            c.text((x, y), STRUT + name)
            go(c, (x + 0.83, y), (x + 1.13, y), width=1.1)
        cup(c, 12.1, y - 0.95, w=2.1, h=1.9, level=0.85, colour=WATER)
        spots = [(12.1 - 0.62 + 0.31 * (k % 5), y - 0.7 + 0.32 * (k // 5)) for k in range(18)]
        order = rng.permutation(18)
        if row == 0:
            for k in range(9):
                dot(c, *spots[k])
            go(c, (2.45, y), (4.5, y), width=1.1)
        else:
            for j, k in enumerate(order):
                dot(c, *spots[k], ring=j < 9)
            go(c, (2.45, y), (4.5, y), width=1.1)
            for k in range(ADDED):
                dot(c, 2.75 + 0.27 * (k % 5), y + 1.25 + 0.27 * (k // 5), ring=True)
            go(c, (3.29, y + 1.05), (3.29, y + 0.15), color=TITRANT, width=1.3)
        c.text((12.1, y - 1.3), STRUT + ("9 found" if row == 0 else "18 found"), color=ANALYTE)
    c.text((1.35, 3.65), STRUT + "equal portions", color="mutedtext")
    c.text((4.25, 3.4), STRUT + "10 added", pos="right", color=TITRANT)
    c.text((7.3, 0.35), STRUT + "9 of the 10 added ones come back: $R$ = 90 \\%", color=TITRANT)
