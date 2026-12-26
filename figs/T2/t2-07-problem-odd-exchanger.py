"""T2, Chapter 7, fig:hxr-problem-odd-exchanger. Two drawings of one exchanger, one of them wrong."""

from _t2_07 import FULL, figure, graph, lines, page, profile, words


@figure("t2-07-problem-odd-exchanger", size=(FULL, 2.9), kind="graph",
        alt="Two graphs with the same temperatures at the ends: hot from 90 to 50 degrees, cold from 75 at the same end to 15. In P both lines are flat on the left, where they are close, and steep on "
            "the right. In Q both are steep on the left and flat on the right.")
def views(c):
    page(c, FULL, 2.9)
    import math
    n = 3 * math.log(35 / 15)
    right = profile(90, 15, 1.5, 1.0, n)
    assert abs(right[0][2] - 75) < 0.01 and abs(right[-1][1] - 50) < 0.01
    odd = [(1 - x, 140 - h, 90 - k) for x, h, k in right][::-1]
    for x, name, pts in ((1.4, "P", right), (8.0, "Q", odd)):
        g = graph(c, (x, 1.4, x + 5.1, 5.8), (0, 1), (0, 100), [0, 1], [0, 15, 50, 75, 90], "share of the wall", "°C")
        lines(c, g, pts)
        words(c, x + 2.55, 6.7, name)
