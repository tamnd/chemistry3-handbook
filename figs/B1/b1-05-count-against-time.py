"""B1, Chapter 5, fig:fld-count-time. The time to try all shapes of a chain, for two and for three windows at each residue."""

import math

from _b1 import PROTEIN, STRUT, page, tint
from _b1_03 import bar, graph
from _b1_05 import COLD, HOT
from chb.figlib import FULL, figure

YEAR = 3.156e7
AGE = math.log10(1.4e10 * YEAR)                           # the age of the universe in powers of ten of a second


@figure("b1-05-count-against-time", size=(FULL, 3.2), kind="graph",
        alt="A graph of the time to try all shapes, in powers of ten of a second, against the number of residues from 0 to 100. Two straight lines climb from 10 to the minus 13. With three windows the line reaches 10 to the 34.7 at 100 "
            "residues, with two windows 10 to the 17.1. A dashed line marks the age of the universe near 10 to the 17.6. A narrow band low in the picture, from a few millionths to some thousandths of a second, shows real folding.")
def draw(c):
    page(c, FULL, 3.2)
    at = graph(c, 1.75, 1.35, 11.0, 5.75, (0, 100), (-15, 40), range(0, 101, 20), range(-10, 41, 10), "number of residues", "time to try all shapes, in seconds",
               fy=lambda v: f"$10^{{{v}}}$" if v else "$1$")
    p, q = at(0, math.log10(3e-6)), at(100, math.log10(9e-3))
    bar(c, p[0], p[1], q[0] - p[0], q[1] - p[1], color=PROTEIN, fill=tint(PROTEIN, 0.5))
    c.text((q[0] - 0.1, p[1] - 0.05), STRUT + "how fast small proteins fold", pos="below left", color=PROTEIN, gap=1)
    c.segment(at(0, AGE), at(100, AGE), color="ink", width=1.0, dash="dashed")
    c.text(at(2, AGE), STRUT + "age of the universe", pos="above right", gap=1)
    for k, colour, words, n in ((3, HOT, "three windows", 82), (2, COLD, "two windows", 62)):
        c.path([at(0, -13), at(100, 100 * math.log10(k) - 13)], color=colour, width=2.0)
        c.text(at(n, n * math.log10(k) - 13), STRUT + words, pos="above left" if k == 3 else "below right", color=colour, gap=3)
    assert f"{100 * math.log10(3) - 13:.1f}" == "34.7" and f"{100 * math.log10(2) - 13:.1f}" == "17.1" and f"{AGE:.1f}" == "17.6"
