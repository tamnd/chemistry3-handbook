"""P2, Chapter 8, fig:pro-solution-box. A weak base in a small box, and the same base with more water."""

import math

from _p2_08 import BASE, PROTON, places

from chb.figlib import FULL, figure, tint

N = 10                                                 # molecules of the base in all
K = 2 * 2 / 8                                          # two of ten are split in the small box
WET = (-3 * K + math.sqrt(9 * K * K + 4 * 3 * K * N)) / 2      # split when the box is three times as large
assert abs(WET - 3.2) < 0.02
H = 3.1
BOXES = ((0.0, 2.9, 2), (3.9, 8.7, round(WET)))        # left side, width, split molecules
assert abs(8.7 / 2.9 - 3) < 1e-9
GREY = "#C9CED6"


def base(c, x, y, proton):
    c.circle((x - 0.07 * proton, y), 0.21, n=36, fill=GREY, width=0.6)
    if proton:
        c.circle((x + 0.2, y), 0.11, n=24, fill=tint(PROTON, 0.25), width=0.6)
        c.segment((x - 0.17, y), (x + 0.03, y), width=1.1)
        c.segment((x - 0.07, y - 0.1), (x - 0.07, y + 0.1), width=1.1)


def hydroxide(c, x, y):
    c.circle((x, y), 0.18, n=36, fill=tint(BASE, 0.6), width=0.6)
    c.segment((x - 0.09, y), (x + 0.09, y), width=1.1)


@figure("p2-08-solution-box", size=(FULL, 2.25), kind="particles",
        alt="Two boxes, the right one three times as large. The left one has 8 molecules of the base, 2 ions BH plus and 2 "
            "hydroxide ions. The right one has 7 molecules of the base, 3 ions BH plus and 3 hydroxide ions.")
def solution_box(c):
    for n, (x0, w, split) in enumerate(BOXES):
        c.path([(x0, 0), (x0 + w, 0), (x0 + w, H), (x0, H)], closed=True, width=0.9, fill="#F7F9FB")
        for k, (x, y) in enumerate(places(N + split, (x0 + 0.4, 0.36, x0 + w - 0.4, H - 0.36), 0.62, seed=n + 4)):
            if k < N:
                base(c, x, y, k >= N - split)
            else:
                hydroxide(c, x, y)
    y = -0.65
    base(c, 2.0, y, False)
    c.label((2.3, y), "\\mathrm{B}", pos="right", tick=True)
    base(c, 5.0, y, True)
    c.label((5.4, y), "\\mathrm{BH^+}", pos="right", tick=True)
    hydroxide(c, 8.6, y)
    c.label((8.9, y), "\\mathrm{OH^-}", pos="right", tick=True)
    c.view(-0.1, 12.7, -1.0, H + 0.1)
