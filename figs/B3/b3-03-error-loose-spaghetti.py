"""B3, Chapter 3, fig:pkg-error. Three pictures of packed DNA and what each can explain."""

import math

import numpy as np
from _b3 import DNA, PROTEIN, cross, hook, page, tint
from _b3_01 import panel, words
from _b3_03 import heap, loop
from chb.figlib import FULL, figure

ROWS = ("it fits into the nucleus", "neighbours stay together", "a page can be read")
RIGHT = {"a heap": (1, 0, 1), "a perfect fibre": (1, 1, 0), "loops with feet": (1, 1, 1)}


def beads(c, pts, step, r=0.085):
    gone, last = 0.0, pts[0]
    for p in pts[1:]:
        gone += math.dist(p, last)
        last = p
        if gone >= step:
            gone -= step
            c.circle(p, r, fill=tint(PROTEIN, 0.6), color=PROTEIN, width=0.6)


@figure("b3-03-error-loose-spaghetti", size=(FULL, 2.75), aspect="auto", kind="story",
        alt="Three panels. A heap: it fits into the nucleus and can be read, but neighbours do not stay together. A perfect fibre: it fits and keeps its neighbours, but it cannot be read. Loops with feet: all three marks are right.")
def spaghetti(c):
    page(c, FULL, 2.75)
    for k, (name, marks) in enumerate(RIGHT.items()):
        x0, x = 0.1 + 4.45 * k, 0.1 + 4.45 * k + 2.17
        panel(c, x0, 0.1, x0 + 4.35, 6.85)
        words(c, x, 6.45, name)
        y = 4.15
        if k == 0:
            c.path(heap((x, y), 1.75, 520, 0.09, 4, stiff=0.5), color=DNA, width=0.9)
        if k == 1:
            t = np.linspace(0, 1, 900)
            pts = [(x - 1.75 + 3.5 * u, y + 0.75 * math.sin(2 * math.pi * 9 * u)) for u in t]
            c.path(pts, color=DNA, width=1.0)
            beads(c, pts, 0.36, 0.13)
        if k == 2:
            for turn, r in ((90, 0.72), (18, 0.62), (162, 0.62), (234, 0.6), (306, 0.6)):
                a = math.radians(turn)
                foot = (x + 0.42 * math.cos(a), y + 0.42 * math.sin(a))
                pts = loop(*foot, r, turn, foot=10)
                c.path(pts, color=DNA, width=1.0)
                beads(c, pts, 0.3, 0.095)
                u, v = 0.17 * math.sin(a), -0.17 * math.cos(a)
                c.segment((foot[0] - u, foot[1] - v), (foot[0] + u, foot[1] + v), color="#C2410C", width=2.6)
        for j, (row, good) in enumerate(zip(ROWS, marks, strict=True)):
            v = 1.55 - 0.5 * j
            (hook if good else cross)(c, x0 + 0.4, v, 0.14)
            words(c, x0 + 0.72, v, row, "right")
