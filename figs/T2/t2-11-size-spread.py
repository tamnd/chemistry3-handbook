"""T2, Chapter 11, fig:scd-size-spread. Two invented spreads of the sizes with the same mass under them."""

import math

from _t2 import MOLECULES, WRONG, page, says, words
from _t2_01 import graph, under
from chb.figlib import FULL, figure


@figure("t2-11-size-spread", size=(FULL, 2.8), kind="graph",
        alt="Two humps over an axis of widths from 0 to 1 millimetre. The one with seeds is narrow and high and stands at half a "
            "millimetre. The one without seeds is low and broad and lies at smaller widths.")
def views(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.3, 1.4, 12.6, 6.0), (0, 1), (0, 7.4), [0, 0.2, 0.4, 0.6, 0.8, 1], [], "width of the crystals in mm", "mass at this width")


    def hump(middle, wide):
        f = lambda x: math.exp(-(math.log(max(x, 1e-6) / middle) ** 2) / (2 * wide * wide)) / max(x, 1e-6)
        whole = sum(f((i + 0.5) / 2000 * 2) for i in range(2000)) / 1000
        return lambda x: f(x) / whole


    for f, ink, at, name in ((hump(0.5, 0.12), MOLECULES, (0.6, 5.6), "with good seeds"), (hump(0.24, 0.55), WRONG, (0.05, 4.1), "without seeds")):
        c.path([g(i / 200, f(i / 200)) for i in range(201)], color=ink, width=2.0)
        under(c, g, f, 0, 1, ink, k=0.86)
        words(c, *g(*at), name, pos="right", colour=ink)
    says(c, 13.2, 0.3, "invented")
