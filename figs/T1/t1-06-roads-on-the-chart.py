"""T1, Chapter 6, Section 6. What people do to air, as four roads from one state."""

from _t1 import page
from _t1_06 import ENERGY, WATER, at_percent, chart, dew, dot, drop, p_star, words

from chb.figlib import FULL, figure

H = 3.6
T, W = 25, at_percent(25, 60)
DEW = dew(0.6 * p_star(25))


@figure("t1-06-roads-on-the-chart", size=(FULL, H), kind="graph",
        alt="The chart of moist air with four arrows from one state at 25 degrees Celsius and 60 percent. Warming goes level to the right, drying goes down, wetting with steam goes up. Cooling goes level to the left until the line of 100 percent and then turns and goes down along it. Drops stand at that part of the road.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.45, 1.35, 12.3, 8.05), (100, 70, 50, 30, 10), xticks=range(0, 41, 10))
    p = at(T, W)
    road = dict(width=2.4, arrow="->")
    c.path([p, at(35.5, W)], color=ENERGY, **road)
    c.path([p, at(T, 4.2)], color="#8F5B00", **road)
    c.path([p, at(T, 18.6)], color="#6D28D9", **road)
    c.path([p, at(DEW, W), *(at(DEW - (DEW - 7) * k / 30, at_percent(DEW - (DEW - 7) * k / 30, 100)) for k in range(1, 31))], color=WATER, **road)
    dot(c, p, "ink", 0.11)
    dot(c, at(DEW, W), WATER, 0.1, "white")
    words(c, *at(31, W + 1.5), "warming", colour=ENERGY, halo=True)
    words(c, *at(21.2, W + 1.5), "cooling", colour=WATER, halo=True)
    words(c, *at(24.6, 6.0), "drying", pos="left", colour="#8F5B00", halo=True)
    words(c, *at(25.4, 16.4), ["wetting", "with steam"], pos="right", colour="#6D28D9", halo=True)
    for t, w in ((14.0, 7.6), (11.8, 6.2), (15.2, 6.0)):
        drop(c, *at(t, w), 0.11)
    words(c, *at(16.4, 6.6), "drops", pos="right", gap=0, colour=WATER, halo=True)
    words(c, *at(DEW - 0.4, W + 1.3), "dew point", pos="left", colour=WATER)
