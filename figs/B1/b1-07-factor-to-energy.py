"""B1, Chapter 7, fig:enz-factor-energy. The factor in speed against the energy, at 25 °C."""

import math

from _b1 import RIGHT, STRUT, page
from _b1_07 import FORTY, RT, graph
from chb.figlib import FULL, figure

MARKS = [(10, "ten", 5.7), (1e6, "a million", 34.2), (1 / FORTY, "twenty billion", 58.6)]
for factor, _, energy in MARKS:
    assert round(RT * math.log(factor), 1) == energy


@figure("b1-07-factor-to-energy", size=(0.95 * FULL, 2.7), kind="graph",
        alt="The factor in speed, on a scale of powers of ten, against the energy in kilojoules per mole. The graph is a straight line from 1 at zero to "
            "ten to the twelfth at 68. Three points are marked: a factor of ten at 5.7, a million at 34.2 and about twenty billion at 58.6.")
def draw(c):
    page(c, 0.95 * FULL, 2.7)
    at = graph(c, 1.5, 1.35, 10.6, 4.75, (0, 70), (0, 12), range(0, 71, 10), range(0, 13, 2), r"$\Delta\Delta G$ in kJ/mol",
               "factor in speed", fy=lambda k: f"$10^{{{k}}}$")
    c.segment(at(0, 0), at(12 * math.log(10) * RT, 12), color=RIGHT, width=2.2)
    for factor, name, energy in MARKS:
        p = at(energy, math.log10(factor))
        c.segment(p, (p[0], at(0, 0)[1]), color="ink", width=0.9, dash="dotted")
        c.segment(p, (at(0, 0)[0], p[1]), color="ink", width=0.9, dash="dotted")
        c.circle(p, 0.1, fill="ink", color=None)
        last = factor == MARKS[-1][0]
        c.text((p[0], p[1] + (0.28 if last else -0.1)), STRUT + f"{name}: {energy}", pos="left" if last else "right", gap=6)
