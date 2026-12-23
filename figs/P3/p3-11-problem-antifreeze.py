"""P3, Chapter 11, fig:osm-problem-antifreeze. The freezing curve of glycerol and water."""

from _p3_11 import SUGAR, dot, draw, graph, page

from chb.figlib import WIDE, figure

GLYCEROL = [(0, 0), (18.7, -5), (30.6, -10), (40.0, -15), (47.4, -20), (53.3, -25), (57.9, -30), (61.2, -35), (64.1, -40)]
# The table of Hall 1928 has mol of glycerol for 1 kg of water, and the lowering for one mole. These points (percent by mass, °C) lie on a
# smooth curve through its rows at 2.5, 5.0, 13.9 and 22.0 mol/kg. They agree with the rows to within 0.3 percent of glycerol.


@figure("p3-11-problem-antifreeze", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="Temperature of the first ice against percent of glycerol. The curve falls from 0 degrees through minus 5 at 19 percent, minus 10 at 31, minus 20 at 47 and minus 30 at 58 to minus 40 degrees at 64 percent.")
def glycerol(c):
    page(c, WIDE, 3.0)
    f = graph(c, (0, 70), (-45, 5), (1.3, 1.25, 10.3, 6.7), [0, 10, 20, 30, 40, 50, 60, 70], [-40, -30, -20, -10, 0], "percent of glycerol", "first ice, °C", left=1.0)
    draw(c, f, GLYCEROL, SUGAR, 2.0)
    for p in GLYCEROL[1:]:
        dot(c, f(*p), SUGAR, 0.09)
