"""A1, Chapter 11, fig:cal-run-back. Five additions to one soup, and the line that runs back to the axis."""

from _a1_11 import SOUP, STRUT, best, dots, page, plot, TITRANT

from chb.figlib import FULL, figure

X, Y = (0, 1, 2, 3, 4), (0.080, 0.120, 0.160, 0.200, 0.240)
a, b, *_ = best(X, Y)
assert round(a / b, 9) == 2


@figure("a1-11-run-back-to-zero", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Five red points for additions of 0 to 4 milligrams per litre with signals from 0.080 to 0.240 lie on a line. To the left of zero the line goes on with dashes and meets the axis at -2.0. A brace from there to "
            "zero says: this was in the soup.")
def back(c):
    page(c, FULL, 2.6)
    f = plot(c, (1.0, 1.75, 13.0, 5.75), (-3, 4.4), (0, 0.27), range(-3, 5), (0, 0.08, 0.16, 0.24), "", "", yl=("",) * 4)
    c.segment(tuple(f(0, 0)), tuple(f(0, 0.275)), color="ink", width=1.0)
    c.text(tuple(f(0, 0.29)), STRUT + "signal", color="mutedtext")
    f.curve(lambda t: a + b * t, 0, 4.3, color=SOUP, width=2.2)
    f.curve(lambda t: a + b * t, -2, 0, color=SOUP, width=1.8, dash="dashed")
    dots(f, X, Y, SOUP, 0.1)
    for x, y in zip(X, Y, strict=True):
        c.text(tuple(f(x, y) + (0.2, -0.28)), f"{y:.3f}", pos="right", size="small")
    c.circle(tuple(f(-2, 0)), 0.13, n=20, fill="white", color=TITRANT, width=1.8)
    c.brace(tuple(f(-2, 0.004) + (0, 0.1)), tuple(f(0, 0.004) + (0, 0.1)), color=TITRANT)
    c.text(tuple(f(-0.6, 0.026) + (0, 0)), STRUT + "in the soup", color=TITRANT)
    c.text(tuple(f(2.2, 0) + (0, -0.85)), STRUT + "added, mg/L", color="mutedtext")
    c.text(tuple(f(-2, 0) + (0, -0.95)), STRUT + "2.0 mg/L were there", color=TITRANT)
