"""B3, Chapter 2, fig:dhm-ball-and-cell. A path of 2000 steps by chance in space, seen from one side, with the size that the rule of the chapter gives for the DNA of E. coli, and the cell at the same scale."""

import math

import numpy as np
from _b3 import DNA, EDGE, page, tint
from _b3_01 import cell, words
from _b3_numbers import LETTERS, RISE, STIFF
from chb.figlib import FULL, figure

STEPS = 2000


@figure("b3-02-ball-and-cell", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A large loose tangle of thread, more than ten micrometres wide, and beside it at the same scale a small rounded cell, 2 micrometres long.")
def ball_and_cell(c):
    page(c, FULL, 3.4)
    size = math.sqrt(2 * STIFF * LETTERS["E. coli"] * RISE) / 1000                   # µm
    if abs(size - 12.4) > 0.05:
        raise ValueError(f"the ball has {size} µm")
    best = None
    for seed in range(300):
        rng = np.random.default_rng(seed)
        way = np.concatenate([[[0, 0, 0]], np.cumsum(rng.normal(0, size / math.sqrt(3 * STEPS), (STEPS, 3)), axis=0)])
        miss = abs(np.linalg.norm(way[-1]) - size) + abs(math.sqrt(((way - way.mean(axis=0)) ** 2).sum(axis=1).mean()) - size / math.sqrt(6))
        if best is None or miss < best[0]:
            best = (miss, way)
    way = best[1][:, :2]
    a, b = way.min(axis=0), way.max(axis=0)
    s = min(7.4 / (b - a)[1], 8.4 / (b - a)[0])
    mid = (a + b) / 2
    c.path([(4.6 + s * (p[0] - mid[0]), 4.55 + s * (p[1] - mid[1])) for p in way], color=tint(DNA, 0.15), width=0.6)
    cell(c, 11.3, 5.2, 2 * s, 0.9 * s)
    words(c, 11.3, 5.2 + 0.45 * s + 0.4, r"the cell, 2 µm")
    c.segment((11.3 - 2.5 * s, 2.0), (11.3 + 2.5 * s, 2.0), color=EDGE, width=1.3)
    words(c, 11.3, 1.6, "5 µm", colour="mutedtext")
    words(c, 4.6, 0.35, "its DNA in salt water, computed")
