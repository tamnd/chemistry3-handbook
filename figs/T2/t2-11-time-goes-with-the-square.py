"""T2, Chapter 11, fig:scd-time-goes-with-the-square. The volume of filtrate against the time for ex:scd-press, with the four jobs and the
promise of the first minute."""

import math

from _t2 import WATER, WRONG, page, says, words
from _t2_01 import graph
from _t2_11 import dot, filter_time
from chb.figlib import FULL, figure


@figure("t2-11-time-goes-with-the-square", size=(FULL, 3.0), kind="graph",
        alt="A curve that climbs steeply at first and then bends over. Four dots stand at 2, 7, 27 and 108 minutes. A steep dashed "
            "line shows how it would go on with the speed of the first minute.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.6, 1.4, 12.4, 6.4), (0, 120), (0, 0.9), [0, 20, 40, 60, 80, 100, 120], [0, 0.2, 0.4, 0.6, 0.8], "time in minutes", "filtrate in cubic metres")
    vs = [i / 500 for i in range(421)]
    c.path([g(filter_time(v) / 60, v) for v in vs], color=WATER, width=2.1)
    first = (-100 + math.sqrt(100**2 + 4 * 1.0e4 * 60)) / 2.0e4
    c.path([g(0, 0), g(0.88 / first, 0.88)], color=WRONG, width=1.2, dash="dashed")
    for v, t in ((0.1, "2 min"), (0.2, "7 min"), (0.4, "27 min"), (0.8, "108 min")):
        dot(c, g(filter_time(v) / 60, v), WATER)
        words(c, *g(filter_time(v) / 60 + 1.6, v - 0.045), t, pos="right", colour=WATER)
    words(c, *g(13.5, 0.83), "as the first minute promised", pos="right", colour=WRONG)
    says(c, 13.2, 0.3, "computed")
