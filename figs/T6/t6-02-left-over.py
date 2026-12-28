"""T6, Chapter 2, fig:rfd-left-over. What is left over from the best first-order and the best second-order fit to all fourteen readings."""

from _t6 import GREY, curve, mol, page, plot, ring, says, words
from _t6_02 import ALL, ONE, TWO, band, fit, law

from chb.figlib import FULL, figure


@figure("t6-02-left-over", size=(FULL, 3.6), kind="graph",
        alt="Two strips against time. Above, for first order, the leftovers go down to minus 0.12 and then up to plus 0.12 in a "
            "bow. Below, for second order, they stay close to zero, up and down without a pattern.")
def views(c):
    page(c, FULL, 3.6)
    for y0, n, ink, name, extra in ((5.0, 1, ONE, "first order", ""), (1.5, 2, TWO, "second order", "time, min")):
        k, _ = fit(n, ALL)
        ticks = (0, 50, 100, 150, 200)
        at = plot(c, (1.7, y0, 12.6, y0 + 2.6), (0, 210), (-0.13, 0.13), ticks, (-0.1, 0, 0.1), extra, "", ytick=lambda v: f"{v:.1f}".replace("-", "−") if v else "0")
        band(c, at, 0, 210, lambda t: -0.01, lambda t: 0.01)
        c.segment(at(0, 0), at(210, 0), color=GREY, width=0.8)
        for t, v in ALL:
            d = v - law(n, k)(t)
            assert abs(d) < 0.128, d
            c.segment(at(t, 0), at(t, d), color=ink, width=1.1)
            ring(c, *at(t, d), colour=ink)
        words(c, *at(208, -0.075), name, pos="left", colour=ink)
    words(c, 1.45, 8.55, "reading minus curve, mol/L", pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "invented readings")
