"""A1, Chapter 11, fig:cal-answer-additions. The line of the wine runs back to the axis; the dashed line has the colour of the wine taken off."""

from _a1_11 import SOUP, STRUT, TITRANT, WATER, best, dots, page, plot

from chb.figlib import FULL, figure

X, Y = (0, 1, 2, 3), (0.152, 0.213, 0.270, 0.333)
a, b, s, *_ = best(X, Y)
ZERO, LESS = a / b, (a - 0.012) / b
U = s / b * (1 / 4 + (ZERO + 1.5) ** 2 / 5) ** 0.5
assert (round(ZERO, 2), round(LESS, 2), round(U, 3)) == (2.53, 2.33, 0.054), (ZERO, LESS, U)


@figure("a1-11-answer-additions", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Four red points on a line that runs back to the axis at -2.53, with a short bar of 0.054 to each side. A dashed grey line lies 0.012 lower and meets the axis at -2.33.")
def answer(c):
    page(c, FULL, 2.45)
    f = plot(c, (0.6, 1.25, 13.0, 5.5), (-4, 3.8), (0, 0.38), range(-4, 4), (0, 0.1, 0.2, 0.3), "iron added to the flask, mg/L", "", yl=("",) * 4)
    c.segment(tuple(f(0, 0)), tuple(f(0, 0.385)), color="ink", width=1.0)
    c.text(tuple(f(0, 0.41)), STRUT + "signal", color="mutedtext")
    f.curve(lambda t: a + b * t, -ZERO, 3.6, color=SOUP, width=2.0)
    f.curve(lambda t: a - 0.012 + b * t, -LESS, 3.6, color=WATER, width=1.7, dash="dashed")
    dots(f, X, Y, SOUP, 0.1)
    y = f(0, 0)[1]
    c.segment((f(-ZERO - U, 0)[0], y), (f(-ZERO + U, 0)[0], y), color=TITRANT, width=6)
    c.text((f(-ZERO - U, 0)[0] - 0.1, y + 0.35), r"$-2.53 \pm 0.05$", pos="left", color=TITRANT)
    c.text((f(-LESS, 0)[0] + 0.95, y + 0.18), "$-2.33$", pos="right", color=WATER)
