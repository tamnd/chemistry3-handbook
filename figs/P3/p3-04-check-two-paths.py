"""P3, Chapter 4, fig:one-check-two-paths. Two paths from A to B in the plane of T and S."""

from _p3_04 import COLD, HEAT, page, ph, say

from chb.figlib import WIDE, figure

H = 1.95
UP = lambda s: 330 + 25 * (s - 1) + 34 * (s - 1) * (6 - s)
DOWN = lambda s: 330 + 25 * (s - 1) - 13 * (s - 1) * (6 - s)
assert UP(1) == DOWN(1) and UP(6) == DOWN(6) and all(UP(1 + k / 10) > DOWN(1 + k / 10) for k in range(1, 50))


@figure("p3-04-check-two-paths", size=(WIDE, H), kind="graph",
        alt="The plane of temperature and entropy with two points A and B. Path 1 goes from A to B in a high arch, path 2 in a low one.")
def two(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 7), (0, 640), box=(0.8, 0.7, 9.3, 4.1))
    f.axes("S", "T", "", "", xticks=(), yticks=(), over=0.25, grid=False)
    for g, col, name, up in ((UP, HEAT, "path 1", 1), (DOWN, COLD, "path 2", -1)):
        f.curve(g, 1, 6, color=col, width=1.8)
        c.arrow(f(3.4, g(3.4)), f(3.6, g(3.6)), color=col, width=1.8)
        say(c, *f(3.5, g(3.5)), name, col, "above" if up > 0 else "below", gap=5)
    for s, name, pos in ((1, "A", "left"), (6, "B", "right")):
        c.circle(f(s, UP(s)), 0.1, color=None, fill="ink")
        say(c, *f(s, UP(s)), name, pos=pos, gap=5)
