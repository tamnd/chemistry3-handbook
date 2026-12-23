"""A1, Chapter 11, fig:cal-shift-tilt. A soup that adds a height, and a soup that turns the line."""

from _a1_11 import SOUP, STRUT, W, WATER, page, plot

from chb.figlib import FULL, figure

COPY = (("a shift", lambda t: 0.030 + 0.05 * t, "blank of soup: 0.030"), ("a tilt", lambda t: 0.04 * t, "blank of soup: 0"))


@figure("a1-11-shift-or-tilt", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two plots with the grey line of the water. Left, a shift: the red line of the soup runs beside it, higher by 0.030 everywhere, also at zero. Right, a tilt: the red line begins at the same zero and climbs less.")
def two(c):
    page(c, FULL, 2.6)
    for k, (name, fn, words) in enumerate(COPY):
        x0 = 1.2 + k * W / 2
        f = plot(c, (x0, 1.2, x0 + 5.0, 5.0), (0, 4.2), (0, 0.25), (0, 1, 2, 3, 4), (0, 0.1, 0.2), "mg/L of dye", "signal", head=name)
        f.curve(lambda t: 0.05 * t, 0, 4.1, color=WATER, width=2.2)
        f.curve(fn, 0, 4.1, color=SOUP, width=2.2)
        for t in (1, 2, 3, 4):
            c.arrow(tuple(f(t, 0.05 * t)), tuple(f(t, fn(t))), color=SOUP, width=1.0)
        p = f(0, fn(0))
        c.circle(tuple(p), 0.12, n=20, fill="white", color=SOUP, width=1.6)
        c.text((x0 + 2.0, 1.5), STRUT + words, pos="right", color=SOUP, size="small")
