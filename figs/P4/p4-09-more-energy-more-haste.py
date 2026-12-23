"""P4, Chapter 9, fig:alo-more-energy-more-haste. The share of good swings against the energy, for 3, 6 and 12 springs."""

from _p4_09 import COOL, FORMED, FULL, HOT, SMALL, frame, math, page, powers, text

from chb.figlib import figure

H = 2.7


def good(e, s):
    return (1 - 1 / e) ** (s - 1)


assert [f"{good(e, 6):.2g}" for e in (1.15, 1.5, 2, 3)] == ["3.8e-05", "0.0041", "0.031", "0.13"]


@figure("p4-09-more-energy-more-haste", size=(FULL, H), kind="graph",
        alt="The share of good swings on powers of ten against the energy from 1 to 4 times the threshold, for 3, 6 and 12 springs. All three curves rise steeply at first. At the same energy the share is largest for 3 "
            "springs and smallest for 12.")
def haste(c):
    page(c, FULL, H)
    f = frame(c, (1, 4), (-6, 0), (1.6, 0.95, 9.9, 6.0))
    yt, yl = powers(-6, 0, 2)
    f.axes("E/E_0", "P", "", "", xticks=(1, 2, 3, 4), yticks=yt, yticklabels=yl, over=0.3)
    for s, col in ((3, COOL), (6, FORMED), (12, HOT)):
        x0 = 1 / (1 - 10 ** (-6 / (s - 1)))
        f.curve(lambda e, s=s: math.log10(good(e, s)), x0, 4, color=col, width=2.0)
        text(c, *f(4, math.log10(good(4, s)) + (0.12 if s == 3 else -0.1)), f"{s} springs", col, "right", gap=5, size=SMALL)
