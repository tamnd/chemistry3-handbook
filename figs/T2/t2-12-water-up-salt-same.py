"""T2, Chapter 12, fig:mbr-water-up-salt-same. Water and salt through the skin, and the salt in the fresh water, for the example with four pressures."""

from _t2 import MARK, WATER, page, says, words
from _t2_01 import graph
from _t2_12 import SALT, flow

from chb.figlib import FULL, figure


@figure("t2-12-water-up-salt-same", size=(FULL, 2.8), kind="graph",
        alt="Two graphs against the pressure from 26 to 70 bar. On the left the water rises on a straight line and the salt stays "
            "flat at 1.75 grams. On the right the salt in the fresh water falls from 0.44 grams in a litre at 30 bar to 0.05 at 60 "
            "bar.")
def views(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.3, 1.5, 6.0, 5.9), (20, 70), (0, 45), [30, 40, 50, 60, 70], [0, 10, 20, 30, 40], "pressure in bar", "through each m² in an hour")
    c.path([g(26, 0), g(70, 44)], color=WATER, width=2.0)
    c.path([g(26, 1.75), g(70, 1.75)], color=SALT, width=2.0)
    words(c, *g(43, 25), "water, in L", pos="left", colour=WATER)
    words(c, *g(58, 5), "salt, in g", colour=SALT)
    f = graph(c, (8.2, 1.5, 12.9, 5.9), (20, 70), (0, 0.5), [30, 40, 50, 60, 70], [0, 0.1, 0.2, 0.3, 0.4, 0.5], "pressure in bar", "salt in the fresh water in g/L")
    c.path([f(29.5 + 40.5 * i / 100, 1.75 / flow(29.5 + 40.5 * i / 100)) for i in range(101)], color=SALT, width=2.0)
    for p in (30, 40, 55, 60):
        c.circle(f(p, 1.75 / flow(p)), 0.09, fill=SALT, color=SALT, layer=MARK)
        c.circle(g(p, flow(p)), 0.09, fill=WATER, color=WATER, layer=MARK)
    says(c, 13.2, 0.35, "computed")
