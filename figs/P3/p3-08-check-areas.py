"""P3, Chapter 8, fig:fug-check-areas. A cold line (0.85 of the critical temperature) with a level that lies too high."""

from _p3_08 import P, area, cuts, dot, line, page, physics, tint, waals, words

from chb.figlib import FULL, figure

T, LEVEL = 0.85, 0.56


@figure("p3-08-check-areas", size=(0.9 * FULL, 2.8), aspect="auto", kind="graph",
        alt="A line with a loop and a level. The area that the loop cuts out below the level is more than three times as large as the area above it.")
def check(c):
    page(c, 0.9 * FULL, 2.8)
    a, m, b = cuts(LEVEL, T)
    low, high = -area(a, m, T, LEVEL), area(m, b, T, LEVEL)
    assert waals(T)[0] < LEVEL and 3 < low / high < 4.5
    f = physics.Frame(c, (0.4, 3.6), (-0.02, 0.95), box=(0.9, 0.9, 11.3, 6.4))
    f.axes("", "", "", "", xticks=(), yticks=(), grid=False)
    for v0, v1 in ((a, m), (m, b)):
        c.path([tuple(f(v, P(v, T))) for v in (v0 + (v1 - v0) * k / 90 for k in range(91))], closed=True, fill=tint("#0F6868", 0.7), color=None)
    line(c, f, [(v, P(v, T)) for v in (0.45 + 3.15 * k / 3000 for k in range(3001))], "ink", 1.8)
    c.segment(tuple(f(0.4, LEVEL)), tuple(f(3.6, LEVEL)), color="ink", width=1.0, dash="dashed")
    for v in (a, m, b):
        dot(c, f(v, LEVEL), "ink", 0.08)
    words(c, 0.2, 6.8, "pressure", "mutedtext", pos="right")
    words(c, 6.1, 0.4, "volume")
