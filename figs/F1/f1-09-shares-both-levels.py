"""F1, Chapter 9, fig:eig-shares-both. The shares of the two atoms in both levels, for a gap of three couplings."""

from _f1_09 import FIRST, SECOND
from _f1_09b import HIGH, LOW, SHARE

from chb.figlib import FULL, figure

S = round(100 * SHARE)
assert S == 92 and LOW < 0 < 3 < HIGH


@figure("f1-09-shares-both-levels", size=(FULL, 1.9), kind="graph",
        alt="Two bars of 100 percent, one above the other. The upper level: 8 percent on the left atom and 92 on the right one, no electrons. "
            "The lower level: 92 percent on the left atom and 8 on the right one, with two electrons.")
def shares_both(c):
    long = 6.4
    for y, s, words, two in ((1.1, 100 - S, "upper level", False), (0, S, "lower level", True)):
        x = long * s / 100
        for a, b, k in ((0, x, FIRST), (x, long, SECOND)):
            c.path([(a, y - 0.27), (b, y - 0.27), (b, y + 0.27), (a, y + 0.27)], closed=True, color=k, fill=k, width=0.5)
        big = (0, x) if s > 50 else (x, long)
        c.text((sum(big) / 2, y), f"{S} \\%", pos="center", gap=0, color="white")
        small = -0.15 if s < 50 else long + 0.15
        c.text((small, y), f"{100 - S} \\%", pos="left" if s < 50 else "right", gap=0, color=FIRST if s < 50 else SECOND)
        c.text((-1.15, y), words, pos="left", gap=0)
        if two:
            for dx in (0, 0.42):
                c.circle((long + 1.35 + dx, y), 0.14, color="ink", fill="ink")
            c.text((long + 2.1, y), "two electrons", pos="right", gap=0)
        else:
            c.text((long + 1.2, y), "empty", pos="right", gap=0, color="muted")
    c.text((0, 1.75), "atom with the lower orbital", pos="right", gap=0, color=FIRST)
    c.text((long, 1.75), "the other atom", pos="left", gap=0, color=SECOND)
    c.view(-3.1, long + 4.3, -0.45, 2.05)
