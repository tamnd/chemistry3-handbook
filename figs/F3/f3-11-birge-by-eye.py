"""F3, Chapter 11, fig:man-birge-by-eye. Three sets of six values with a Birge ratio of 0.4, 1.0 and 3.7."""

import math

from _f3_11 import IN, OUT, PCB, join

from chb.figlib import FULL, figure

QUIET = [("", x, 1.0) for x in (33.8, 34.2, 33.5, 33.9, 34.5, 33.4)]
HONEST = [("", x, u) for x, u in ((33.2, 0.9), (34.8, 0.8), (33.7, 0.7), (32.7, 0.8), (34.3, 0.9), (33.0, 0.7))]


@figure("f3-11-birge-by-eye", size=(FULL, 2.1), kind="graph",
        alt="Three graphs with six bars each. In the first all dots lie near one level and the bars are much longer than the differences, 0.4. "
            "In the second about four of six bars reach the level line, 1.0. In the third most bars miss it by several lengths, 3.7.")
def birge_by_eye(c):
    def y(v):
        return 1.85 * (v - 31) / 6
    for k, (values, want) in enumerate(((QUIET, 0.4), (HONEST, 1.0), (PCB, 3.7))):
        x0 = 2.3 * k
        m, _, chi, _ = join(values)
        ratio = math.sqrt(chi / 5)
        assert abs(ratio - want) < 0.05, ratio
        c.segment((x0, y(m)), (x0 + 1.95, y(m)), color=OUT, width=1.0)
        for i, (_, v, u) in enumerate(values):
            x = x0 + 0.2 + 0.31 * i
            c.segment((x, y(v - u)), (x, y(v + u)), color=IN, width=1.5)
            for e in (-u, u):
                c.segment((x - 0.06, y(v + e)), (x + 0.06, y(v + e)), color=IN, width=1.1)
            c.point((x, y(v)), color=IN, r=2.4)
        c.label((x0 + 0.97, y(30.6)), rf"R_\mathrm{{B}} = {want}", pos="center")
