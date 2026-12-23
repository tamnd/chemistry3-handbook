"""A1, Chapter 8, fig:rdx-too-early. Starch at the start, with much iodine locked in clumps, and starch near the end, with a few iodines in open coils."""

import math

import numpy as np
from _a1_08 import STRUT, TITRANT, frame, iodine, page, spread, thio

from chb.figlib import FULL, figure

H = 2.6
INK = "#4F7A3A"


def thread(c, x, y, r, turns, seed):
    """A chain of starch that lies in a loose heap."""
    rng = np.random.default_rng(seed)
    a, b = rng.uniform(0, 6.28, 2)
    t = np.linspace(0, turns * 2 * math.pi, 40 * turns)
    s = r * (0.62 + 0.38 * np.cos(0.41 * t + b))
    c.path([(x + p * math.cos(w + a), y + p * math.sin(1.13 * w + a)) for p, w in zip(s, t, strict=True)], color=INK, width=1.5)


@figure("a1-08-starch-too-early", size=(FULL, H), aspect="auto", kind="particles",
        alt="Left: a large dark clump of starch threads with many iodine molecules inside, and triangles of thiosulfate that reach only the outside. Right: three "
            "loose threads with one or two iodine molecules each, and thiosulfate beside each of them.")
def early(c):
    page(c, FULL, H)
    frame(c, 0.1, 0.85, 6.55, 5.8, "starch at the start", "much iodine, locked in a clump")
    frame(c, 6.9, 0.85, 13.35, 5.8, "starch at the straw yellow", "little iodine, easy to reach")
    c.circle((3.3, 3.35), 1.55, fill="#D5D9EA", color=None, layer=0)
    for k in range(5):
        thread(c, 3.3 + 0.35 * math.cos(1.3 * k), 3.35 + 0.35 * math.sin(1.3 * k), 1.15, 3, k)
    for k, (x, y) in enumerate(spread(17, 2.05, 2.1, 4.55, 4.6, 0.5, 4)):
        iodine(c, x, y, 0.14, turn=0.7 * k)
    for k in range(9):
        w = 2 * math.pi * k / 9 + 0.2
        thio(c, 3.3 + 2.3 * math.cos(w), 3.35 + 2.02 * math.sin(w), 0.19)
    for k, (x, y, n) in enumerate(((8.3, 4.35, 2), (11.7, 4.25, 1), (9.9, 2.15, 2))):
        thread(c, x, y, 0.75, 2, 10 + k)
        for j in range(n):
            iodine(c, x + 0.62 * (j - (n - 1) / 2), y + 0.12 * (-1) ** j, 0.14, turn=0.6 * j)
        for w in ((0.4, 3.5) if n == 2 else (0.4,)):
            thio(c, x + 1.12 * math.cos(w), y + 0.75 * math.sin(w), 0.19)
        thio(c, x + 0.1, y - 0.98, 0.19)
    c.text((13.2, 1.25), STRUT + "triangle: thiosulfate", pos="left", color=TITRANT)
