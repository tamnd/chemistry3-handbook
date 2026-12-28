"""T3, Chapter 2, fig:hzx-limits-move. Limits for benzene at work in the United States, 1946 to 1997."""

import math

from _t3 import MASS, WRONG, page, words
from _t3_02 import graph
from chb.figlib import FULL, figure


@figure("t3-02-limits-move", size=(FULL, 3.0), kind="graph",
        alt="A graph with years from 1940 to 2000 and parts in a million on a scale with steps of ten. Filled points: 100 in 1946, "
            "35 in 1948, 10 in 1969, 0.5 in 1997. A ring at 1 in 1978 with the words stopped by a court. Each point has the name of"
            " its body.")
def views(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.6, 1.0, 12.6, 6.4), (1940, 2000), (-1, 2.4), range(1940, 2001, 10), (-1, 0, 1, 2), "", "parts of benzene in a million parts of air", yticklabels=["0.1", "1", "10", "100"])
    P = [(1946, 100, "1946: list of the hygienists", 0), (1948, 35, "1948: Massachusetts", 0), (1969, 10, "1969: office for standards", 0), (1978, 1, "1978: stopped by a court", 1), (1997, 0.5, "1997: the hygienists", 0)]
    for x, v, t, ring in P:
        y = math.log10(v)
        f.point(x, y, color=WRONG if ring else MASS, r=3.6, hollow=bool(ring))
        p = f(x, y)
        if x == 1997:
            words(c, p[0], p[1] - 0.45, t, pos="left")
        elif ring:
            words(c, p[0] - 0.2, p[1], t, pos="left", colour=WRONG)
        else:
            words(c, p[0] + 0.2, p[1], t, pos="right")
