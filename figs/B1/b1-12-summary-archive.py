"""B1, Chapter 12, fig:dna-summary. The unit, the pair, the stack, and the one OH group."""

from itertools import pairwise

import numpy as np
from _b1 import DNA, page, tint
from _b1_12 import (
    GREY,
    HOT,
    RNA,
    SECOND,
    WET,
    frame,
    group,
    heading,
    line,
    paint,
    panel,
    pentagon,
    plate,
    say,
    tile,
)
from chb.figlib import FULL, figure

H = 2.15


def unit(c, x, y, ink, letter, oh=False):
    s = pentagon((x, y), 0.42)
    c.polygon([s[n] for n in ("C1", "O4", "C4", "C3", "C2")], color=ink, width=1.4, fill=tint(ink, 0.85))
    five = s["C4"] + (-0.1, 0.4)
    p = five + (-0.3, 0.42)
    c.path([s["C4"], five, p], color=ink, width=1.4)
    c.circle(p, 0.23, color=None, fill=WET)
    heading(c, p[0], p[1], "P", "white")
    c.segment(s["C1"], s["C1"] + (0.25, 0), color=ink, width=1.6)
    tile(c, s["C1"] + (0.25, 0), letter, ink, 0.6, 0.75)
    if oh:
        q = s["C2"] + (0.25, -0.5)
        line(c, s["C2"], q, 0, 0.18, HOT, 1.4)
        group(c, q, "OH", colour=HOT)


@figure("b1-12-summary-archive", size=(FULL, H), kind="drawing",
        alt="Four panels. The unit: a phosphate, a ring of the sugar and a strip with the letter A. The pair: the flat bases G and C, with three marks at each edge that fit. The stack: flat pairs on top of each other, each a little turned, with two bands at their ends. The other family: the unit in purple with the letter U and an OH group in orange at carbon 2 prime.")
def f(c):
    page(c, FULL, H)
    for k, (name, words) in enumerate((("the unit", "DNA"), ("the pair", "one width"), ("the stack", "3.4 Å"), ("the OH group", "RNA"))):
        x = 0.25 + 3.28 * k
        panel(c, x, 0.95, x + 3.1, 4.6)
        heading(c, x + 1.55, 5.0, name)
        say(c, x + 1.55, 0.5, words, GREY)
    unit(c, 1.6, 2.6, DNA, "A")
    unit(c, 1.6 + 3 * 3.28, 2.6, RNA, "U", True)
    o = (0.25 + 3.28 + 1.55, 2.9)
    plate(c, "G", frame(o, 0.245), DNA, size=0.11)
    plate(c, "C", frame(o, 0.245, True), SECOND, 0.7, size=0.11)
    x, y = 0.25 + 2 * 3.28 + 1.55, 1.3
    rows = np.arange(0, 10)
    pieces = []
    for ink, shift in ((SECOND, 130), (DNA, 0)):
        a = np.radians(np.linspace(0, 9, 73) * 36 + shift)
        q = np.stack([x + 0.95 * np.cos(a), np.linspace(y, y + 0.33 * 9, 73)], axis=1)
        pieces += [(-np.sin(a[i + 1]), ink, 2.6, q[i:i + 3]) for i in range(0, 72, 2)]
    for r in rows:
        a, b = np.radians(36 * r), np.radians(36 * r + 130)
        ends = [np.array([x + 0.95 * np.cos(v), y + 0.33 * r, -np.sin(v)]) for v in (a, b)]
        cut = [ends[0] + k / 6 * (ends[1] - ends[0]) for k in range(7)]
        pieces += [((u[2] + v[2]) / 2, tint(DNA, 0.45), 2.2, [u[:2], v[:2]]) for u, v in pairwise(cut)]
    paint(c, pieces)
