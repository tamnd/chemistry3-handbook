"""T3, Chapter 1, fig:www-chance-of-three. The chance that all barriers fail, with and without a common cause."""

import math

from _t3 import MASS, WRONG, page, says, words
from _t3_01 import all_fail, graph
from chb.figlib import FULL, figure


@figure("t3-01-chance-of-three", size=(FULL, 3.0), kind="graph",
        alt="A graph with one to four barriers on the lower axis and the chance in one year in powers of ten on the other. The "
            "lower points fall in a straight line from one in a hundred to one in a hundred million. The upper points begin at the "
            "same height, fall to one in a thousand and stay there.")
def views(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.5, 1.3, 9.0, 6.4), (0.6, 4.4), (-8.5, -1), (1, 2, 3, 4), range(-8, -1), "number of barriers", "chance that all fail in one year", grid=True,
              yticklabels=[f"$10^{{{p}}}$" for p in range(-8, -1)])
    for common, ink, dash in ((0.0, MASS, "solid"), (1e-3, WRONG, "dashed")):
        pts = [(n, math.log10(all_fail(n, common=common))) for n in range(1, 5)]
        f.curve(([p[0] for p in pts], [p[1] for p in pts]), color=ink, width=1.1, dash=dash)
        for x, y in pts:
            f.point(x, y, color=ink, r=2.6, hollow=common > 0)
    words(c, 9.3, f(4, -3)[1], ["with one knife:", "the third barrier adds", "almost nothing"], pos="right", colour=WRONG)
    words(c, 9.3, f(4, -7.6)[1], ["barriers that do not", "know each other"], pos="right", colour=MASS)
    says(c, 13.2, 0.25, "computed")
