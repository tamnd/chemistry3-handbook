"""Q1, Chapter 9, fig:nud-one-neighbour. State 1 with a little of state 2, and the cloud before and after."""

from _q1_09 import COUPLING, FULL, GAP, GREY, INK, KINETIC, SQUARE, TOTAL, W, frame, line, math, page, psi, signs, text, under, walls

from chb.figlib import figure

H = 2.8
SHOW = 0.2                                                         # the share of state 2 in the figure
N = 1 / math.sqrt(1 + SHOW * SHOW)
assert round(-COUPLING / GAP, 3) == 0.032
new = lambda x: N * (psi(1, x) + SHOW * psi(2, x))


@figure("q1-09-one-neighbour-is-enough", size=(FULL, H), kind="graph",
        alt="Left: a box with the function of state 1, one hill, and a small wave of state 2, positive in the left half and negative in the right half. Their sum is a hill that leans to the left. Right: a box with a floor that rises to the right, "
            "the round cloud before and the new cloud, whose hill has moved to the left, to the low side.")
def neighbour(c):
    page(c, FULL, H)
    f = frame(c, (0, 1), (-0.6, 1.75), (0.6, 0.9, 5.8, 6.4))
    walls(c, 0.6, 5.8, 0.9, 6.5, floor=False)
    c.segment(f(0, 0), f(1, 0), color=INK, width=0.6)
    line(c, f, lambda x: psi(1, x), 0, 1, GREY, 1.4, "dashed")
    signs(c, f, lambda x: SHOW * psi(2, x), 0, 1)
    line(c, f, new, 0, 1, TOTAL, 2.0)
    text(c, *f(0.79, 1.05), "state 1", GREY, "above right", gap=0)
    text(c, *f(0.25, 0.3), "$0.2\\,\\times$ state 2", INK, "above", gap=2)
    text(c, *f(0.28, 1.36), "the sum", TOTAL, "above left", gap=0)
    x0, x1 = 7.4, W - 0.45
    g = frame(c, (0, 1), (0, 2.6), (x0, 1.6, x1, 6.3))
    walls(c, x0, x1, 0.9, 6.5, floor=False)
    c.path([(x0, 0.95), (x1, 0.95), (x1, 1.6)], closed=True, color=KINETIC, width=1.0, fill="#F3D3DA")
    c.segment((x0, 1.6), (x1, 1.6), color=INK, width=0.6)
    under(c, g, lambda x: new(x) ** 2, 0, 1, SQUARE, 0.78)
    line(c, g, lambda x: psi(1, x) ** 2, 0, 1, GREY, 1.4, "dashed")
    line(c, g, lambda x: new(x) ** 2, 0, 1, SQUARE, 1.9)
    text(c, *g(0.74, 1.2), "before", GREY, "above right", gap=2)
    text(c, *g(0.25, 1.75), "after", SQUARE, "above left", gap=0)
    text(c, x0 + 0.1, 0.5, "low floor", INK, "right", gap=0)
    text(c, x1 - 0.1, 0.5, "high floor", INK, "left", gap=0)
