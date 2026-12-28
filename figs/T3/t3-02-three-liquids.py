"""T3, Chapter 2, fig:hzx-three-liquids. The liquids A, B and C on the map."""

import math

from _t3 import GONE, MASS, page, words
from _t3_02 import LIQUIDS, liquid_map, same_quotient
from chb.figlib import FULL, figure


@figure("t3-02-three-liquids", size=(FULL, 3.4), kind="graph",
        alt="The same map with three points. C lies at 1 part in a million and 0.02 millibars, on the line with the quotient 20. B "
            "lies at 10 and 2, on the line 200. A lies at 500 and 200, on the line 400. The lines are thin, and the point A lies "
            "farthest to the upper left of them.")
def views(c):
    page(c, FULL, 3.4)
    f = liquid_map(c, (1.6, 1.4, 10.4, 7.4))
    P = {n: (math.log10(m), math.log10(p)) for n, p, m, _ in LIQUIDS}
    for n, _, _, q in LIQUIDS:
        e = same_quotient(c, f, q, GONE, dash="solid" if n == "A" else "dashed", width=1.0)
        top = e[1] > 7.3
        words(c, e[0] + (0.45 if n == "B" else (-0.45 if n == "A" else 0.15)), e[1] + (0.3 if top else 0), f"HQ = {q}", pos="center" if top else "right", colour=GONE)
    f.curve(([P[k][0] for k in "CBA"], [P[k][1] for k in "CBA"]), color=MASS, dash="dotted", width=1.2)
    for n, (x, y) in P.items():
        f.point(x, y, color=MASS, r=4.2)
        p = f(x, y)
        words(c, p[0] + 0.3, p[1] - (0.5 if n == "A" else 0.15), "liquid " + n, pos="right", colour=MASS)
