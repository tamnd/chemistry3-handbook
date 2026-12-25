"""M1, Chapter 11, fig:tac-insertion. Four frames of an insertion at a metal: the monomer comes, lies at the empty place, goes in between the metal and the chain, and the other place is empty now."""

import math

from _m1_11 import CRYSTAL, GREY, ONE, WRONG, lines, page, panel, words
from chb.figlib import FULL, figure





@figure("m1-11-insertion-in-four-frames", size=(FULL, 2.9), aspect="auto", kind="mechanism",
        alt="Four panels with a violet metal atom. In the first the chain is on the left and a two-carbon monomer comes from the right. In the second the monomer lies at the right place. In the third four dashed bonds make a ring. In the fourth the longer chain is on the right and the left place is empty.")
def insertion_in_four_frames(c):
    page(c, FULL, 2.9)
    for k, title in enumerate(("1. It comes", "2. It lies down", "3. It goes in", "4. Free again")):
        x0 = 0.1 + 3.35 * k
        panel(c, x0, 0.15, x0 + 3.2, 6.5, k=0.97)
        words(c, x0 + 0.1, 6.95, title, pos="right")
        x, y = x0 + 1.55, 2.2
        left, right = (x - 0.85, y + 0.75), (x + 0.85, y + 0.75)
        if k < 2:
            c.segment((x, y), left, color="ink", width=1.8)
        if k == 3:
            c.segment((x, y), right, color=ONE, width=1.8)
        way = {0: [left], 1: [left], 2: [left], 3: [right]}[k]
        s = 1 if k == 3 else -1
        x1, y1 = way[0]
        extra = [(x1 + 0.0 * s, y1 + 0.75), (x1 - 0.55 * s, y1 + 1.2)] if k == 3 else []
        tail = extra + ([(x1 - 0.55, y1 + 1.95), (x1 - 1.1, y1 + 2.35), (x1 - 1.1, y1 + 2.95)] if k == 3 else [(x1 + 0.1, y1 + 0.75), (x1 - 0.3, y1 + 1.35), (x1 + 0.1, y1 + 1.95)])
        new = [way[0]] + tail[:1] if k == 3 else []
        c.path(way + tail, color="ink", width=1.8)
        for j, p in enumerate(way + tail):
            c.circle(p, 0.12, fill=ONE if (k == 3 and j < 2) else "#4B5563", color="white", width=0.4)
        if k == 0:
            a, b = (x + 1.1, y + 2.1), (x + 1.1, y + 2.75)
            c.arrow((x + 1.05, y + 1.85), (x + 0.92, y + 1.2), color=GREY)
        elif k == 1:
            a, b = (x + 0.75, y + 0.75), (x + 1.2, y + 0.3)
            a, b = (x + 0.62, y + 1.05), (x + 1.1, y + 0.6)
            c.segment((x + 0.2, y + 0.2), (x + 0.75, y + 0.72), color=ONE, width=1.4, dash="dashed")
        elif k == 2:
            a, b = (x + 0.75, y + 0.85), (x + 0.1, y + 1.6)
            for p, q in (((x, y), left), ((x, y), a), (b, left)):
                c.segment(p, q, color=ONE, width=1.6, dash="dashed")
        if k < 3:
            if k == 2:
                c.segment(a, b, color=ONE, width=2.0)
            else:
                dx, dy = b[0] - a[0], b[1] - a[1]
                d = math.hypot(dx, dy)
                nx, ny = -0.06 * dy / d, 0.06 * dx / d
                for t in (-1, 1):
                    c.segment((a[0] + t * nx, a[1] + t * ny), (b[0] + t * nx, b[1] + t * ny), color=ONE, width=1.4)
            for p in (a, b):
                c.circle(p, 0.12, fill=ONE, color="white", width=0.4)
        if k in (0, 3):
            c.circle(right if k == 0 else left, 0.27, color=WRONG, width=1.3, dash="dashed")
        c.circle((x, y), 0.3, fill=CRYSTAL, color="white", width=0.6)
        lines(c, x0 + 1.6, 1.15, (("the right place", "is empty"), ("the pair of the double", "bond holds it"), ("one bond opens,", "two bonds form"), ("now the left place", "is empty"))[k], colour=GREY)
