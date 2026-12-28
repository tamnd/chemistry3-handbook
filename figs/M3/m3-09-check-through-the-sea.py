"""M3, Chapter 9, fig:lum-check-sea. The light that is left in two fibres."""

import math

from _m3_09 import CRACK, PULL, curve, page, plot, says, words

from chb.figlib import FULL, figure

H = 2.8


def left(db, km):
    return 10 ** (-db * km / 10)


assert round(20 / 0.17) == 118 and round(20 / 0.14) == 143


@figure("m3-09-check-through-the-sea", size=(FULL, H), aspect="auto", kind="graph",
        alt="The share of light that is left, on a scale of powers of ten from 100 percent to 0.1 percent, against the distance from 0 to 180 kilometres. Two straight lines fall from 100 percent. Line A is steeper and "
            "crosses the dashed line of 1 percent a little before 120 kilometres. Line B crosses it a little after 140.")
def sea(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.25, 12.3, 6.0), (0, 180), (-1, 2), range(0, 181, 20), (-1, 0, 1, 2), "distance in km", "light that is left, in percent", grid=True, ytick=lambda v: ("0.1", "1", "10", "100")[v + 1])
    for db, name, ink in ((0.17, "A", CRACK), (0.14, "B", PULL)):
        curve(c, at, lambda u, db=db: 2 + math.log10(left(db, u)), 0, min(180, 30 / db), colour=ink, width=2.0, n=4)
        x, y = at(100, 2 - 0.1 * db * 100)
        words(c, x + (-0.35 if name == "A" else 0.25), y + (-0.2 if name == "A" else 0.3), name, colour=ink)
    c.segment(at(0, 0), at(180, 0), color="ink", width=1.4, dash="dashed")
    says(c, 13.3, 0.25, "computed", pos="left")
