"""P1, Chapter 2, fig:mol-coins-on-a-line. The mass of the first n coins against n, and the bag read on the line."""

from _p1_02 import EURO1, MARK, PACK, RUNNING

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SHOWN = [n for n in RUNNING if n < 250]


@figure("p1-02-coins-on-a-line", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="A graph of the mass in grams against the number of coins, from 0 to 260. Nine measured points, from 1 to "
            "200 coins, lie on one straight line through zero. A dashed line goes from 1879.9 g on the axis of mass to "
            "the line, and down to 250 coins.")
def coins_on_a_line(c):
    f = ph.Frame(c, (0, 270), (0, 2100))
    f.axes("N", "m", "", "g", xticks=range(0, 251, 50), yticks=range(0, 2001, 500), grid=False, over=(10, 120))
    one = RUNNING[20] / 20
    f.curve(lambda n: one * n, 0, 266, color=EURO1)
    for n in SHOWN:
        f.point(n, RUNNING[n], color=EURO1)
    c.path([(0, PACK), (250, PACK), (250, 0)], color=MARK, width=0.9, dash="dashed")
    c.text((12, PACK + 25), "the bag, 1879.9 g", pos="above right", color=MARK, gap=1)
    c.text((112, 700), "slope: the mass of one coin", pos="right")
