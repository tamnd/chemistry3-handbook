"""T2, Chapter 12, fig:mbr-mbr-front-in-a-bed. The front in a bed of 2 m after six days, and the exit against the time, for a front that keeps its shape."""

from _t2 import MARK, MOLECULES, WATER, page, says, words
from _t2_01 import graph
from _t2_12 import CARBON, SALT, bed, first, front

from chb.figlib import FULL, figure


@figure("t2-12-front-in-a-bed", size=(FULL, 3.5), kind="graph",
        alt="Above, a bed of 2 metres with full green grains on the left and pale grains on the right, and under it the gas along "
            "the bed: 1 as far as 0.9 metres, then a fall to 0 at 1.3 metres. Below, the gas at the exit against the time: 0 until "
            "day 10, then a rise to 1 on day 12.2. A dashed line marks day 6.")
def views(c):
    page(c, FULL, 3.5)
    L, W, D, NOW = 2.0, 0.4, 0.18, 6.0                                   # m, m/day, days
    assert round((L - W / 2) / D, 1) == 10.0 and round(L / D, 1) == 11.1 and round((L + W / 2) / D, 1) == 12.2
    bed(c, 1.4, 7.7, 9.4, 8.5, lambda s: front(s * L, D * NOW, W), r=0.12, up=False)
    c.arrow((0.4, 8.1), (1.3, 8.1), color=CARBON, width=1.6)
    c.arrow((9.5, 8.1), (10.4, 8.1), color=WATER, width=1.6)
    g = graph(c, (1.4, 5.0, 9.4, 6.9), (0, L), (0, 1.1), [0, 0.5, 1, 1.5, 2], [0, 0.5, 1], "place in the bed in m", "gas, as a share of the entry")
    c.path([g(L * i / 400, front(L * i / 400, D * NOW, W)) for i in range(401)], color=MOLECULES, width=2.1)
    h = graph(c, (1.4, 1.35, 9.4, 3.25), (0, 14), (0, 1.1), [0, 2, 4, 6, 8, 10, 12, 14], [0, 0.5, 1], "time in days", "gas at the exit, as a share of the entry")
    c.path([h(14 * i / 700, front(L, D * 14 * i / 700, W)) for i in range(701)], color=CARBON, width=2.1)
    c.segment(h(NOW, 0), h(NOW, 1.1), color=SALT, width=1.1, dash="dashed")
    c.circle(h(NOW, 0), 0.09, fill=SALT, color=SALT, layer=MARK)
    words(c, 9.65, 6.2, ["on day 6 the front", "is at 1.08 m"], pos="right", colour=MOLECULES)
    words(c, 9.65, 2.6, ["the first trace on", "day 10, the end of", "the front on day 12.2"], pos="right", colour=CARBON)
    words(c, h(NOW, 0)[0] + 0.15, h(0, 0.72)[1], "this moment", pos="right", colour=SALT)
    words(c, 10.6, 8.1, "exit", pos="right", colour=WATER)
    says(c, 13.2, 0.3, "computed")
