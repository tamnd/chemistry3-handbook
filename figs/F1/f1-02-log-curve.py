"""F1, Chapter 2, fig:lgs-log-curve. The graph of the decimal logarithm from 0.05 to 10, with two doublings."""

from _f1_02 import GREEN, RED, VIOLET, lg

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-02-log-curve", size=(FULL, 2.7), kind="graph",
        alt="The curve of the decimal logarithm of x for x up to 10. It passes minus 1 at 0.1, 0 at 1 and 1 at 10. Two steps are drawn "
            "at the curve, from 1 to 2 and from 5 to 10. Both have the height 0.30, but the second is five times as wide.")
def log_curve(c):
    f = ph.Frame(c, (0, 10), (-1.3, 1), box=(0, 0, 19, 9.2))
    f.axes("x", r"\log_{10} x", "", "", xticks=(), yticks=(-1, -0.5, 0, 0.5, 1), over=0.5)
    for x in range(1, 11):
        c.tick(f(x, 0), (0, 1), length=4)
        c.label(f(x, 0), str(x), pos="below", size="footnotesize", gap=4, tick=True)
    c.segment(f(0, 0), f(10.3, 0), color="muted", width=0.6)
    c.curve(f.fn(lg, 0.0501, 10, n=900), color=GREEN, width=1.8)
    for a, colour, side in ((1, RED, "right"), (5, VIOLET, "right")):
        c.path([f(a, lg(a)), f(2 * a, lg(a)), f(2 * a, lg(2 * a))], color=colour, width=1.1)
        c.label(f(2 * a, lg(a) + 0.15), "0.30", pos=side, color=colour, gap=4)
        assert round(lg(2 * a) - lg(a), 2) == 0.30
    c.points([f(0.1, -1), f(1, 0), f(10, 1)], color=GREEN, r=2.6)
    c.label(f(0.1, -1), "(0.1, -1)", pos="right", gap=6)
