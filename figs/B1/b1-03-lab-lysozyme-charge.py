"""B1, Chapter 3, fig:ami-lysozyme-curve. The charge of lysozyme from its letters, in three ways, and the measured isoelectric point."""

import numpy as np
from _b1 import GROUPS, page
from _b1_03 import graph
from _b1_numbers import CHAIN, with_proton

from chb.figlib import WIDE, figure

COUNT = {"Lys": 6, "Arg": 11, "His": 1, "Asp": 7, "Glu": 2, "Tyr": 3}          # the eight Cys are joined in pairs
MEASURED = 11.35


def z(ph, arg=CHAIN["Arg"], tyr=3):
    q = with_proton(ph, CHAIN["amino end"]) + with_proton(ph, CHAIN["acid end"]) - 1
    q = q + sum(COUNT[n] * with_proton(ph, arg if n == "Arg" else CHAIN[n]) for n in ("Lys", "Arg", "His"))
    return q + sum(COUNT[n] * (with_proton(ph, CHAIN[n]) - 1) for n in ("Asp", "Glu")) + tyr * (with_proton(ph, CHAIN["Tyr"]) - 1)


def zero(**k):
    low, high = 5.0, 14.0
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if z(mid, **k) > 0 else (low, mid)
    return low


@figure("b1-03-lab-lysozyme-charge", size=(WIDE, 3.1), kind="graph",
        alt="Three computed curves of the charge of lysozyme against the pH from 2 to 13. They begin near plus 18, are at plus 8 at pH 7 and fall to "
            "zero. With the values of the chapter the zero is at pH 10.7, with 13.8 for arginine at 10.8, and with three tyrosines that keep their "
            "proton at 11.5. A dotted line shows the measured isoelectric point, 11.35.")
def draw(c):
    page(c, WIDE, 3.1)
    at = graph(c, 1.3, 1.35, 9.0, 5.4, (2, 13), (-10, 20), range(2, 14), range(-10, 21, 5), "pH", "mean charge",
               fy=lambda v: f"${v:+d}$" if v else "$0$", zero=True)
    ph = np.linspace(2, 13, 221)
    ways = (({}, "accent", "solid", "values of the chapter", 10.72), ({"arg": 13.8}, "ink", "dashed", "13.8 for Arg", 10.80),
            ({"tyr": 0}, GROUPS["plus"], "dash dot", "the three Y keep their proton", 11.48))
    assert round(z(7.0), 1) == 8.2 and round(z(9.0), 1) == 6.5
    c.segment(at(MEASURED, -10), at(MEASURED, 11), color="mutedtext", width=1.2, dash="dotted")
    c.text(at(MEASURED, 11), "measured", pos="above", color="mutedtext", gap=3)
    for k, (change, colour, dash, words, wanted) in enumerate(ways):
        assert round(zero(**change), 2) == wanted
        c.path([at(x, y) for x, y in zip(ph, z(ph, **change)) if y > -10], color=colour, width=1.8, dash=dash)
        y = 3.12 - 0.5 * k
        c.segment((1.7, y - 0.35), (2.5, y - 0.35), color=colour, width=1.8, dash=dash)
        c.text((2.6, y - 0.35), words, pos="right", gap=2)
