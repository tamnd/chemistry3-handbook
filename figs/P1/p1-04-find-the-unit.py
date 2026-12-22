"""P1, Chapter 4, fig:nuc-find-the-unit. The misfit of the thirteen charges of millikan1917, Table VII, against the size of
the unit. The still picture of interactive/find-the-unit."""

from _p1_04 import BEST, NEG, POS, misfit

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("p1-04-find-the-unit", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="A graph of the misfit against the size of the unit from 2 to 12. The curve goes up and down between 0.24 and "
            "0.38, and at a unit of 4.91 it falls into a deep and narrow hole, down to 0.04. A second hole, at half this "
            "unit, goes down to 0.07. A dashed line at 0.29 is the "
            "misfit of charges that lie anywhere.")
def find_the_unit(c):
    f = ph.Frame(c, (2, 12), (0, 0.45))
    f.axes("", "", xticks=range(2, 13), yticks=[0, 0.1, 0.2, 0.3, 0.4], grid=False, over=(0.2, 0.02))
    c.segment((2, 0.289), (12, 0.289), color=POS, width=0.8, dash="dashed")
    c.path([(u / 200, misfit(u / 200)) for u in range(400, 2401)], color=NEG, width=1.0)
    c.points([(BEST[1], BEST[0])], color=NEG, r=2.2)
    c.text((BEST[1], BEST[0]), "4.91", pos="right", gap=5, color=NEG)
    half = min((misfit(k / 1000), k / 1000) for k in range(2300, 2600))
    assert round(half[1], 2) == 2.45 and round(half[0], 2) == 0.07
    c.points([(half[1], half[0])], color=NEG, r=1.6)
    c.text((half[1], half[0]), "2.45", pos="right", gap=4, color=NEG, size="footnotesize")
    c.text((12, 0.42), "charges with no unit: 0.29", pos="left", gap=0, color=POS)
    c.text((7, 0), "size of the unit", pos="below", gap=17)
    c.text((2.1, 0.47), "misfit", pos="above right", gap=0)
