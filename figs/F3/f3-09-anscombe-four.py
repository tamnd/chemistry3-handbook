"""F3, Chapter 9, fig:fit-anscombe-four. The four sets of Anscombe, each with its best line."""

from _f3_09 import ANSCOMBE, FOUR, dots, frame, straight

from chb.figlib import FULL, figure

NAMES = ["set 1", "set 2", "set 3", "set 4"]


@figure("f3-09-anscombe-four", size=(FULL, 3.6), panels=4, cols=2, kind="graph",
        alt="Four graphs with the same rising line. Set 1: eleven points scatter around it. Set 2: the points lie on a smooth "
            "arch that crosses the line twice. Set 3: ten points lie on a flatter straight line and one stands far above. "
            "Set 4: ten points stand one above the other at x = 8, and a single one at x = 19 holds the line.")
def anscombe_four(*cs):
    for c, (xs, ys), g, n in zip(cs, ANSCOMBE, FOUR, NAMES, strict=True):
        f = frame(c, (2, 20), (2, 14), (0, 0, 6.0, 2.9), x="x", y="y", xticks=(5, 10, 15, 20), yticks=(4, 8, 12))
        straight(f, g.a, g.b, 2.5, 19.8)
        dots(f, xs, ys)
        c.caption = n
