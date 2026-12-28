"""T6, Chapter 3, fig:sel-how-many-tanks. The chances that a row needs in all for three conversions, against the number of tanks, on an axis in steps of ten."""

import math

from _t6 import TANK, TUBE, mark, page, plot, says, words
from _t6_03 import rowneeds

from chb.figlib import FULL, figure


@figure("t6-03-how-many-tanks", size=(FULL, 3.1), kind="graph",
        alt="Three falling curves of squares over the number of tanks from 1 to 10, with a dot for the tube at the right. For 0.90 "
            "it goes from 9 to 2.6 and the tube 2.3. For 0.99 from 99 to 5.8 and the tube 4.6. For 0.999 from 999 to 10 and the "
            "tube 6.9.")
def views(c):
    page(c, FULL, 3.1)
    at = plot(c, (1.4, 1.4, 9.4, 6.7), (0, 10.6), (0, 3), (1, 2, 3, 4, 5, 6, 7, 8, 9, 10), (0, 1, 2, 3), "number of tanks in the row", "chances in all", grid=False, ytick=lambda v: str(10 ** v))
    for x, ink in ((0.9, "#7DA7D9"), (0.99, TANK), (0.999, "#0B3A66")):
        p = [at(n, math.log10(rowneeds(n, x))) for n in range(1, 11)]
        c.path(p, color=ink, width=1.4)
        for q in p:
            mark(c, *q, ink)
        v = math.log10(rowneeds(0, x))
        e = at(11.6, v)
        c.segment((p[-1][0] + 0.12, p[-1][1]), (e[0] - 0.12, e[1]), color=ink, width=0.8, dash="dotted")
        mark(c, *e, TUBE, r=0.1)
        words(c, 10.5, e[1], f"{rowneeds(0, x):.1f}" + r" for " + f"{100 * x:g}" + r"\,\%", pos="right", colour=ink)
    words(c, 11.4, 4.2, "the tube", colour=TUBE)
    says(c, 13.2, 0.35, "computed, first order")
