"""S14, Chapter 7, fig:rng-lab-plot. Axes for the points of the data lab, with one point drawn."""

from _s14 import MARK, page

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

LONG = 100 * (153.6 - 147.0) / (153.6 - 133.9)
assert round(LONG) == 34


@figure("s14-07-data-lab-bond-lengths", size=(WIDE, 3.4), kind="graph",
        alt="Empty axes with a grid. To the right, the way that the count foretells, from 0 to 100 percent. Upward, the way that the ruler finds, from 0 to "
            "120 percent. A line shows where both are equal. One point is drawn at 0 and 34 percent, for the long bond in C8H8.")
def axes(c):
    page(c, WIDE, 3.4)
    f = ph.Frame(c, (0, 100), (0, 120), box=(1.75, 1.35, 8.55, 8.15))
    for x in range(0, 101, 10):
        c.segment(f(x, 0), f(x, 120), color="light", width=0.6)
    for y in range(0, 121, 10):
        c.segment(f(0, y), f(100, y), color="light", width=0.6)
    c.arrow(f(0, 0), (f(100, 0)[0] + 0.4, f(0, 0)[1]), width=1.0)
    c.arrow(f(0, 0), (f(0, 0)[0], f(0, 120)[1] + 0.3), width=1.0)
    for x in range(0, 101, 20):
        c.text((f(x, 0)[0], f(0, 0)[1] - 0.3), str(x), size="footnotesize")
    for y in range(20, 121, 20):
        c.text((f(0, 0)[0] - 0.15, f(0, y)[1]), str(y), pos="left", size="footnotesize", gap=0)
    c.segment(f(0, 0), f(100, 100), color=MARK, width=1.3)
    c.text((8.65, f(0, 100)[1]), "equal", pos="right", size="small", gap=0, color=MARK)
    c.point(f(0, LONG), color="#BE123C", r=3.0)
    c.label((f(0, LONG)[0] + 0.15, f(0, LONG)[1] + 0.5), r"\text{long bond in }\mathrm{C_8H_8}", pos="right", size="small", color="#BE123C", gap=0)
    c.text((5.15, 0.4), r"way from the count (\%)", size="small")
    c.text((1.95, 8.42), r"way from the ruler (\%)", pos="right", size="small", gap=0)
