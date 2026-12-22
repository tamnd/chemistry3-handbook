"""P1, Chapter 13, fig:gas-boyle-three-graphs. The 25 rows of 1662 as a curve, as a straight line, and as a product."""

from _p1_13 import AIR, LINE, MARK, MEAN, PV, P, V

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-13-boyle-three-graphs", size=(FULL, 2.3), kind="graph",
        alt="Three graphs of the 25 measured points of 1662. The pressure against the volume falls along a curve, from "
            "29 inches of mercury at 48 spaces to 118 at 12 spaces. The pressure against one over the volume is a "
            "straight line that points to zero. The product, divided by its mean, stays between 0.99 and 1.01.")
def three_graphs(c):
    f = ph.Frame(c, (0, 50), (0, 125), box=(0, 0, 11, 13))
    f.axes("", "p", "", "in", xticks=[0, 12, 24, 36, 48], yticks=[0, 30, 60, 90, 120], over=(0.4, 0.8))
    f.curve(lambda v: MEAN / v, MEAN / 122, 50, color=MARK, width=0.9)
    c.points(list(f.pts(V, P)), color=AIR, r=1.7)
    g = ph.Frame(c, (0, 0.09), (0, 125), box=(17.5, 0, 28.5, 13))
    g.axes("", "p", "", "in", xticks=[0, 0.02, 0.04, 0.06, 0.08], yticks=[0, 30, 60, 90, 120], over=(0.4, 0.8))
    g.curve(LINE, 0, 0.088, color=MARK, width=0.9)
    c.points(list(g.pts(1 / V, P)), color=AIR, r=1.7)
    h = ph.Frame(c, (0, 125), (0.96, 1.04), box=(35.5, 0, 46.5, 13))
    h.axes("", r"pV/\overline{pV}", "", "", xticks=[0, 30, 60, 90, 120], yticks=[0.96, 0.98, 1, 1.02, 1.04],
           yticklabels=["0.96", "0.98", "1.00", "1.02", "1.04"], over=(0.4, 0.8))
    h.curve(lambda p: 1, 0, 125, color=MARK, width=0.9)
    c.points(list(h.pts(P, PV / MEAN)), color=AIR, r=1.7)
    for x, name in ((5.5, r"V\ (\mathrm{spaces})"), (23.0, r"1/V\ (1/\mathrm{space})"), (41.0, r"p\ (\mathrm{in})")):
        c.label((x, -2.7), name, pos="center")
