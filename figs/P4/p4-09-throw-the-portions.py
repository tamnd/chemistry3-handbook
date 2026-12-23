"""P4, Chapter 9, fig:alo-throw-the-portions. The still picture of interactive/throw-the-portions: the share after each of the first 200 throws."""

from itertools import islice

from _p4_09 import COOL, FULL, HOT, INK, SMALL, frame, page, share, text, throws

from chb.figlib import figure

H = 2.7
GOOD = [w[0] >= 5 for w in islice(throws(4), 200)]
SUM = [sum(GOOD[:i + 1]) / (i + 1) for i in range(200)]


@figure("p4-09-throw-the-portions", size=(FULL, H), kind="graph",
        alt=f"The share of the throws with five or more portions in the marked spring, against the number of throws from 1 to 200. It jumps about at first and gets calmer. A dashed line shows the count, 0.126. "
            f"After 200 throws there are {sum(GOOD)} good ones, a share of {SUM[-1]:.3f}.")
def throw(c):
    page(c, FULL, H)
    f = frame(c, (0, 200), (0, 0.3), (1.5, 0.95, 9.7, 6.0))
    f.axes(r"\mathrm{throws}", r"\mathrm{share}", "", "", xticks=(0, 50, 100, 150, 200), yticks=(0, 0.1, 0.2, 0.3), yticklabels=("0", "0.1", "0.2", "0.3"), over=0.3)
    c.segment(f(0, share(10, 5, 5)), f(200, share(10, 5, 5)), color=HOT, width=1.0, dash="dashed")
    c.path([f(i + 1, min(s, 0.3)) for i, s in enumerate(SUM)], color=COOL, width=1.4)
    for i, g in enumerate(GOOD):
        if g:
            c.segment(f(i + 1, 0), f(i + 1, 0.012), color=COOL, width=0.8)
    text(c, *f(202, 0.126 + (0.014 if SUM[-1] < 0.126 else -0.014)), "the count: 0.126", HOT, "right", gap=3, size=SMALL)
    text(c, *f(202, SUM[-1] + (-0.014 if SUM[-1] < 0.126 else 0.014)), f"{sum(GOOD)} good ones: {SUM[-1]:.3f}", COOL, "right", gap=3, size=SMALL)
    text(c, *f(80, 0.265), "ten portions, five springs,", INK, "right", gap=0, size=SMALL)
    text(c, *f(80, 0.243), "five needed in the marked one", INK, "right", gap=0, size=SMALL)
