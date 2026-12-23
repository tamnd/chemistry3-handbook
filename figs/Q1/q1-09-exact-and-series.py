"""Q1, Chapter 9, fig:nud-exact-series. Two levels with the gap 4: the exact shift and the sums of two, four and six orders."""

from _q1_09 import FULL, GAIN, GREY, INK, KINETIC, PLUS, TOTAL, frame, line, math, page, text

from chb.figlib import figure

H = 3.0
D = 4
exact = lambda b: math.sqrt(D * D / 4 + b * b) - D / 2
two = lambda b: b * b / D
four = lambda b: two(b) - b ** 4 / D ** 3
six = lambda b: four(b) + 2 * b ** 6 / D ** 5
assert [round(g(3), 3) for g in (exact, two, four, six)] == [1.606, 2.25, 0.984, 2.408]
assert max(abs(g(1) - exact(1)) for g in (two, four, six)) < 0.015


def reach(g):
    """The coupling at which g leaves the picture."""
    return next((b / 500 for b in range(500, 2001) if not 0 <= g(b / 500) <= 2.8), 4)


@figure("q1-09-exact-and-series", size=(FULL, H), kind="graph",
        alt="A graph of the shift against the coupling from 0 to 4, for a gap of 4. Up to a coupling of 1 four curves run together. Beyond 2, marked by a dashed line, the second order runs above the exact curve, the fourth order turns over and falls to zero at 4, and the sixth order shoots up.")
def series(c):
    page(c, FULL, H)
    f = frame(c, (0, 4), (0, 2.8), (1.4, 1.15, 12.0, 6.6))
    f.axes("b", r"\mathrm{shift}", xticks=[0, 1, 2, 3, 4], yticks=[0, 1, 2], over=0.2)
    c.segment(f(2, 0), f(2, 2.8), color=GREY, width=1.0, dash="dashed")
    text(c, *f(2, 2.6), "half of the gap", INK, "left", gap=4)
    for g, col, dash, words, at, pos in ((two, PLUS, "dashed", "second", 3.13, "right"), (four, KINETIC, "solid", "fourth", 3.55, "below left"), (six, GAIN, "dotted", "sixth", 2.88, "left")):
        line(c, f, g, 0, reach(g), col, 1.7, dash)
        text(c, *f(at, g(at)), words, col, pos, gap=5)
    line(c, f, exact, 0, 4, TOTAL, 2.2)
    text(c, *f(3.6, exact(3.6)), "exact", TOTAL, "above left", gap=1)
