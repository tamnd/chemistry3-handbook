"""A3, Chapter 8, fig:ppr-far. np and the root of np(1-p) for 0 to 100 steps, p = 0.5."""

from _a3_08 import FIRST, UNDER, WRONG, lines, math, np, page, plot, spot, tint

from chb.figlib import FULL, figure

H = 3.1


@figure("a3-08-far-and-wide", size=(FULL, H), kind="graph",
        alt="Two lines against the number of steps from 0 to 100. The way of the hill rises evenly to 50 cups. Its scatter rises like a root to 5 cups. A band "
            "around the way shows the width of the hill.")
def far(c):
    page(c, FULL, H)
    f = plot(c, (1.4, 1.35, 11.0, 6.7), (0, 100), (0, 60), range(0, 101, 20), range(0, 61, 10), "steps", "cups")
    s = lambda n: math.sqrt(n * 0.25)
    ns = np.linspace(0, 100, 101)
    c.polygon([*[spot(f, n, n / 2 + 2 * s(n)) for n in ns], *[spot(f, n, max(n / 2 - 2 * s(n), 0)) for n in ns[::-1]]], fill=tint(FIRST, 0.85), color=None, layer=UNDER)
    c.path([spot(f, n, n / 2) for n in ns], color=FIRST, width=2.0)
    c.path([spot(f, n, s(n)) for n in ns], color=WRONG, width=2.0, dash="dashed")
    p = spot(f, 100, 50)
    lines(c, p[0] + 0.2, p[1] + 0.2, ("the way", "$np = 50$"), FIRST, "right")
    p = spot(f, 100, 5)
    lines(c, p[0] + 0.2, p[1] + 0.25, ("the scatter", r"$\sqrt{np(1-p)} = 5$"), WRONG, "right", step=0.5)
    p = spot(f, 38, 39)
    lines(c, p[0], p[1], ("nearly all are", "in this band"), "mutedtext", "center")
