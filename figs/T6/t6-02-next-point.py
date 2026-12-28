"""T6, Chapter 2, fig:rfd-next-point. The start of the interactive figure: the two fits of the opening table drawn on to 300 minutes, one more reading at 150 minutes, and the gap between the laws in errors of 0.01."""

from _t6 import curve, mark, mol, page, plot, says, words
from _t6_02 import EARLY, K1, K2, ONE, TWO, law, readings, same, whisker

from chb.figlib import FULL, figure


@figure("t6-02-next-point", size=(FULL, 3.6), kind="graph",
        alt="Two curves that lie together up to 24 minutes and then part. The second-order one stays higher. At 150 minutes a "
            "vertical bar joins them. Below, a strip shows the gap in errors of a reading. It rises to 17 near 150 minutes and "
            "falls slowly after it.")
def views(c):
    page(c, FULL, 3.6)
    gap = lambda t: 100 * abs(law(2, K2)(t) - law(1, K1)(t))
    same(gap(150), 17.3, 1)
    at = plot(c, (1.4, 4.3, 12.6, 7.9), (0, 300), (0, 1), (), (0, 0.5, 1), "", "concentration, mol/L", ytick=lambda v: f"{v:g}")
    curve(c, at, law(1, K1), 0, 300, colour=ONE, dash="dashed", width=1.6)
    curve(c, at, law(2, K2), 0, 300, colour=TWO, width=1.6)
    readings(c, at, EARLY, r=0.07)
    whisker(c, at(150, law(1, K1)(150)), at(150, law(2, K2)(150)), width=1.6)
    words(c, *at(155, 0.42), "the next reading?", pos="right")
    words(c, *at(255, 0.27), "second order", colour=TWO)
    words(c, *at(230, 0.09), "first order", colour=ONE)
    at = plot(c, (1.4, 1.5, 12.6, 3.3), (0, 300), (0, 20), (0, 50, 100, 150, 200, 250, 300), (0, 10, 20), "time, min", "")
    curve(c, at, gap, 0, 300, colour="ink", width=1.5)
    mark(c, *at(150, gap(150)))
    words(c, 1.7, 3.45, "gap, in errors of a reading", pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "computed from the two fits")
