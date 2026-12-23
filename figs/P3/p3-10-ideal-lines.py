"""P3, Chapter 10, fig:mix-ideal-lines. Two bromides that obey Raoult's law: measured dots and three straight lines."""

from _p3 import page
from _p3_10 import BROMIDES, FIRST, SECOND, pl

from chb.figlib import FULL, figure

H = 2.75
PA, PB = 127.2, 172.6


@figure("p3-10-ideal-lines", size=(FULL, H), kind="graph",
        alt="Pressure in millimetres of mercury against the mole fraction of 1,2-dibromopropane at 85.05 degrees Celsius. Three "
            "straight lines: the part of dibromopropane goes from 0 up to 127, the part of dibromoethane from 173 down to 0, and "
            "the total from 173 to 127. Measured dots lie on all three.")
def ideal_lines(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 1), (0, 200), box=(1.3, 0.9, 9.3, 6.1))
    f.axes(r"x_{\mathrm{A}}", "p", "", "mmHg", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 50, 100, 150, 200))
    x = BROMIDES["x_percent"] / 100
    for name, a, b, colour, dash in (("p1_mmHg", 0, PA, FIRST, "solid"), ("p2_mmHg", PB, 0, SECOND, "dashed"),
                                     ("total_mmHg", PB, PA, "ink", "solid")):
        f.curve(lambda t, a=a, b=b: a + (b - a) * t, 0, 1, color=colour, width=1.1, dash=dash)
        c.points(f.pts(x, BROMIDES[name]), r=2.1, color=colour)
    c.text(f(0.5, 150) + (0, 0.45), "total")
    c.text(f(1, 127) + (0.1, 0), "A, 1,2-dibromopropane", pos="right", color=FIRST)
    c.text(f(1, 0) + (0.35, 0.45), "B, 1,2-dibromoethane", pos="right", color=SECOND)
    c.arrow(f(1, 0) + (0.35, 0.42), f(0.955, 12), color=SECOND, width=0.6)
