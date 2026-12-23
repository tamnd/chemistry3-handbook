"""A1, Chapter 3, fig:std-saucers-mass. The change of mass against the days: the model of washing soda, and the band of the scale."""

from _a1_03 import SALT, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SLOPE = 0.00992 * (69 - 45)               # g a day for 5.00 g of washing soda at 45 percent
END = 7 * SLOPE
assert round(END, 2) == 1.67 and 1 < 0.4 / SLOPE < 2


@figure("a1-03-saucers-mass", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Change of mass in grams against days, from 0 to 7. A grey band from minus 0.02 to plus 0.02 runs along zero. A heavy line, washing soda, falls from zero, leaves the paper at minus 0.4 "
            "on the second day, and a remark says that it ends at minus 1.67 g on day 7. The rest is empty.")
def mass(c):
    page(c, FULL, 2.3)
    f = ph.Frame(c, (0, 7), (-0.4, 0.2), box=(1.9, 1.05, 12.6, 5.1))
    a, b = f(0, -0.02), f(7, 0.02)
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5, 6, 7), yticks=(-0.4, -0.3, -0.2, -0.1, 0, 0.1, 0.2),
           yticklabels=("$-0.4$", "$-0.3$", "$-0.2$", "$-0.1$", "0", "$+0.1$", "$+0.2$"), grid=True)
    c.polygon([(a[0], a[1]), (b[0], a[1]), (b[0], b[1]), (a[0], b[1])], fill="#C9CED6", color=None)
    c.segment(f(0, 0), f(0.4 / SLOPE, -0.4), color=SALT, width=2.6)
    c.text(f(1.35, -0.25) + (0.15, 0), STRUT + "washing soda, calculated:", pos="right", color=SALT)
    c.text(f(1.62, -0.25) + (0.15, -0.55), STRUT + "$-1.67$ g on day 7", pos="right", color=SALT)
    c.text(f(3.0, 0.02) + (0, 0.05), STRUT + "as wide as the scale jumps", pos="above", color="mutedtext")
    c.text((2.05, 5.42), STRUT + "change of mass, g", pos="right", color="mutedtext")
    c.text((12.6, 0.3), STRUT + "days", pos="left", color="mutedtext")
