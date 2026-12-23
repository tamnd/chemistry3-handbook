"""A1, Chapter 11, fig:cal-additions-fail. A background of 0.020 in each glass moves the crossing."""

from _a1_11 import SOUP, STRUT, WATER, WRONG, dots, page, plot

from chb.figlib import FULL, figure

assert round((0.080 + 0.020) / 0.040, 9) == 2.5


@figure("a1-11-what-additions-cannot-mend", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="A grey line of additions meets the axis at -2.0. A red line with the same slope lies higher by 0.020 in every glass and meets the axis at -2.5. Between the two crossings a bar says: 0.5 too much.")
def fail(c):
    page(c, FULL, 2.45)
    f = plot(c, (0.6, 1.2, 13.0, 5.5), (-3, 4.4), (0, 0.29), range(-3, 5), (0, 0.1, 0.2), "added, mg/L", "", yl=("",) * 3)
    c.segment(tuple(f(0, 0)), tuple(f(0, 0.295)), color="ink", width=1.0)
    c.text(tuple(f(0, 0.31)), STRUT + "signal", color="mutedtext")
    for up, ink, start in ((0, WATER, -2.0), (0.020, SOUP, -2.5)):
        f.curve(lambda t, up=up: 0.08 + up + 0.04 * t, 0, 4.2, color=ink, width=2.1)
        f.curve(lambda t, up=up: 0.08 + up + 0.04 * t, start, 0, color=ink, width=1.6, dash="dashed")
        dots(f, range(5), [0.08 + up + 0.04 * t for t in range(5)], ink, 0.09)
    for t in range(1, 5):
        c.arrow(tuple(f(t, 0.08 + 0.04 * t) + (0, 0.1)), tuple(f(t, 0.10 + 0.04 * t) + (0, -0.09)), color=WRONG, width=1.0)
    p, q = f(-2.5, 0), f(-2, 0)
    c.segment((p[0], p[1] + 0.02), (q[0], q[1] + 0.02), color=WRONG, width=6)
    c.text((p[0] - 0.05, p[1] + 0.5), "$-2.5$", color=WRONG)
    c.text((q[0] + 1.15, q[1] + 0.18), "$-2.0$", pos="right", color=WATER)
    c.text(tuple(f(1.45, 0.215)), STRUT + "with 0.020 more", pos="left", color=WRONG)
    c.text(tuple(f(2.7, 0.145)), STRUT + "without a background", pos="right", color=WATER)
