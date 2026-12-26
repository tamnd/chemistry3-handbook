"""B1, Chapter 7, fig:enz-bell. Histidine without its proton, lysine with its proton, and both at once, against the pH. Values of a group in a chain."""

from _b1 import PLUS, POLAR, STRUT, page
from _b1_07 import graph
from _b1_numbers import with_proton
from chb.figlib import FULL, figure

LOW, HIGH = 6.54, 10.40                                    # thurlkill2006
MIDDLE = (LOW + HIGH) / 2


def both(ph):
    return (1 - with_proton(ph, LOW)) * with_proton(ph, HIGH)


assert round(MIDDLE, 2) == 8.47 and round(both(MIDDLE), 2) == 0.98 and round(both(LOW), 2) == 0.5


@figure("b1-07-ph-bell", size=(FULL, 2.75), kind="graph",
        alt="Shares from 0 to 1 against the pH from 3 to 14. A dashed line rises around pH 6.54: histidine without its proton. A dashed line falls around "
            "pH 10.40: lysine with its proton. The thick curve is the product of the two, a bell with its middle at pH 8.47 and a height of 0.98.")
def draw(c):
    page(c, FULL, 2.75)
    at = graph(c, 1.3, 1.35, 11.6, 4.6, (3, 14), (0, 1.1), range(3, 15), (0, 0.5, 1), "pH", "share of the enzymes")
    xs = [3 + 11 * k / 220 for k in range(221)]
    c.path([at(x, both(x)) for x in xs], color="accent", width=3.4)
    c.path([at(x, 1 - with_proton(x, LOW)) for x in xs], color=POLAR, width=1.6, dash="dashed")
    c.path([at(x, with_proton(x, HIGH)) for x in xs], color=PLUS, width=1.6, dash="dashed")
    for x, y in ((LOW, 0.5), (HIGH, 0.5), (MIDDLE, both(MIDDLE))):
        c.segment(at(x, 0), at(x, y), color="ink", width=0.8, dash="dotted")
        c.circle(at(x, y), 0.09, fill="ink", color=None)
    c.text(at(LOW, 0.5), "6.54", pos="right", gap=6)
    c.text(at(HIGH, 0.5), "10.40", pos="left", gap=6)
    c.text(at(MIDDLE, 0.85), "8.47", pos="right", gap=4)
    c.text(at(3.1, 1.0), STRUT + "lysine with its proton", pos="above right", color=PLUS, gap=2)
    c.text(at(13.9, 1.0), STRUT + "histidine without it", pos="above left", color=POLAR, gap=2)
    c.text(at(7.5, 0.25), STRUT + "both at once", color="accent")
