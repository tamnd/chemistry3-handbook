"""F1, Chapter 9, fig:eig-mixture-shares. The lower mixture for four gaps, as bars of 100 percent."""

from _f1_09 import FIRST, SECOND
from _f1_09b import levels

from chb.figlib import FULL, figure

GAPS = (0, 1, 3, 6)
SHARES = [100 * levels(0, g, 1)[2] for g in GAPS]
assert [round(s) for s in SHARES] == [50, 72, 92, 97]


@figure("f1-09-mixture-shares", size=(FULL, 1.9), kind="graph",
        alt="Four level bars, each 100 percent long. For the gaps 0, 1, 3 and 6 the share of the lower orbital is 50, 72, 92 and 97 percent, "
            "and the share of the higher one is the rest.")
def mixture_shares(c):
    long = 8.6
    for i, (g, s) in enumerate(zip(GAPS, SHARES, strict=True)):
        y = -0.78 * i
        x = long * s / 100
        for a, b, k in ((0, x, FIRST), (x, long, SECOND)):
            c.path([(a, y - 0.24), (b, y - 0.24), (b, y + 0.24), (a, y + 0.24)], closed=True, color=k, fill=k, width=0.5)
        c.text((-0.25, y), f"gap {g}", pos="left", gap=0)
        c.text((x / 2, y), f"{s:.0f} \\%", pos="center", gap=0, color="white")
        c.text((long + 0.2, y), f"{100 - round(s)} \\%", pos="right", gap=0, color=SECOND)
    c.text((0, 0.62), "lower orbital", pos="right", gap=0, color=FIRST)
    c.text((long, 0.62), "higher orbital", pos="left", gap=0, color=SECOND)
    c.view(-1.6, 10.3, -2.75, 0.95)
