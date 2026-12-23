"""A1, Chapter 11, fig:cal-problem-additions. The readings of four flasks with wine and iron, without a line."""

from _a1_11 import SOUP, STRUT, dots, page, plot

from chb.figlib import FULL, figure

X, Y = (0, 1, 2, 3), (0.152, 0.213, 0.270, 0.333)


@figure("a1-11-problem-additions", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Four red points over the additions 0, 1, 2 and 3 milligrams of iron per litre, at 0.152, 0.213, 0.270 and 0.333. The axis goes to the left as far as -4, and there is no line.")
def four(c):
    page(c, FULL, 2.3)
    f = plot(c, (0.6, 1.25, 13.0, 5.1), (-4, 3.8), (0, 0.38), range(-4, 4), (0, 0.1, 0.2, 0.3), "iron added to the flask, mg/L", "", yl=("",) * 4)
    c.segment(tuple(f(0, 0)), tuple(f(0, 0.385)), color="ink", width=1.0)
    c.text(tuple(f(0, 0.41)), STRUT + "signal", color="mutedtext")
    dots(f, X, Y, SOUP, 0.1)
    for x, y in zip(X, Y, strict=True):
        c.text(tuple(f(x, y) + (0.22, -0.2)), f"{y:.3f}", pos="right", color=SOUP)
