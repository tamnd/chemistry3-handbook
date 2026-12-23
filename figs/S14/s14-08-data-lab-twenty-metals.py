"""S14, Chapter 8, fig:met-data-lab-twenty-metals. The empty axes for heat against current, with copper."""

from _s14_08 import COPPER, EDGE, MARK, STRUT, page

from chb.figlib import figure
from chb.figlib import physics as ph

SIZE = (4.75, 3.5)


@figure("s14-08-data-lab-twenty-metals", size=SIZE, kind="graph",
        alt="Empty axes from 0 to 120, for the current along the bottom and for heat along the side, with a fine net. A straight line goes from the corner through the point of "
            "copper at 100 and 100.")
def data_lab_twenty_metals(c):
    page(c, *SIZE)
    f = ph.Frame(c, (0, 120), (0, 120), box=(1.7, 1.5, 11.4, 8.0))
    for t in range(10, 121, 10):
        c.segment(f(t, 0), f(t, 120), color="gray!30", width=0.5)
        c.segment(f(0, t), f(120, t), color="gray!30", width=0.5)
    f.axes("", "", xticks=range(0, 121, 20), yticks=range(0, 121, 20), over=(0.2, 0.25))
    c.segment(f(0, 0), f(120, 120), color=MARK, width=1.4)
    c.point(f(100, 100), color=EDGE[COPPER], r=3.2)
    c.text(f(100, 100), STRUT + "copper", pos="below right", gap=4, halo=True)
    c.text((6.5, 0.45), STRUT + "current, copper = 100")
    c.text((1.8, 8.5), STRUT + "heat, copper = 100", pos="right", gap=0)
