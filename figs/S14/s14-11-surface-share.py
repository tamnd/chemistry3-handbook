"""S14, Chapter 11, fig:gia-surface-share. The share of the atoms of a cube that sit on its surface."""

import math

from _s14_11 import LONE, MARK, STRUT, page

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def share(n):
    return 100 * (1 - (1 - 2 / n) ** 3)


POINTS = (4, 10, 100, 1000)
assert [round(share(n), 1) for n in POINTS] == [87.5, 48.8, 5.9, 0.6]


@figure("s14-11-surface-share", size=(WIDE, 2.5), kind="graph",
        alt="A curve that falls from left to right. Lower axis: atoms on a side of the cube, from 2 to 1000, each large step ten times as many. Under it the width of the cube: 2.5 nm for 10 atoms, 25 nm for 100, 250 nm for 1000. "
            "Share on the surface: 87.5 in 100 for 4 atoms, 49 for 10, 6 for 100, 0.6 for 1000.")
def surface_share(c):
    page(c, WIDE, 2.5)
    f = ph.Frame(c, (0.3, 3.0), (0, 100), box=(1.5, 1.55, 10.4, 5.2))
    f.axes("", "", xticks=[1, 2, 3], xticklabels=["10", "100", "1000"], yticks=[0, 25, 50, 75, 100], over=(0.25, 0.2))
    xs = [0.3011 + 0.01 * k for k in range(270)]
    f.curve((xs, [share(10 ** x) for x in xs]), color=MARK, width=2.0)
    for n, words, dx, dy in ((4, "87.5", 0.2, 0.1), (10, "49", 0.2, 0.15), (100, "6", 0.0, 0.35), (1000, "0.6", -0.15, 0.35)):
        p = f(math.log10(n), share(n))
        c.circle(p, 0.09, fill=LONE, color="white", width=0.4)
        c.text((p[0] + dx, p[1] + dy), STRUT + words, pos="right" if dx > 0 else "center", color=LONE, gap=0)
    c.text((5.9, 0.12), STRUT + "atoms on one side of the cube, and its width", size="footnotesize")
    c.text((1.4, 5.85), STRUT + "atoms on the surface, in 100", pos="right", gap=0)
    for n, words in ((10, "2.5 nm"), (100, "25 nm"), (1000, "250 nm")):
        c.text((f(math.log10(n), 0)[0] - (0.15 if n == 1000 else 0), 0.62), STRUT + words, color=LONE)
    c.text((1.4, 0.62), STRUT + "width", color=LONE)
