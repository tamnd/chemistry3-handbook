"""F3, Chapter 13, fig:con-where-the-doubt-went. The relative uncertainties of 2018 before the vote, and where they are after it."""

import math

from _f3_13 import FIXED, READ

from chb.figlib import BACK, FULL, figure

# (constant that was fixed, its relative uncertainty before, quantity that is measured now, its relative uncertainty on the day of the change)
# SI Brochure, 9th edition, resolution 1 of 2018; for the Avogadro constant data/F3/bartl-2017; the charge has half the doubt of h
PAIRS = [("Boltzmann constant", 3.7e-7, "triple point of water", 3.7e-7), ("Planck constant", 1.0e-8, "cylinder of the kilogram", 1.0e-8),
         ("Avogadro constant", 1.0e-8, "molar mass of carbon-12", 4.5e-10), ("charge of the electron", 5.2e-9, "magnetic constant", 2.3e-10)]


@figure("f3-13-where-the-doubt-went", size=(FULL, 2.7), kind="graph",
        alt="Four pairs on a scale of relative uncertainty. The Boltzmann constant had 3.7 parts in ten million; now the triple point of water has as much. The Planck "
            "constant had 1 part in a hundred million; now the cylinder of the kilogram has it. The Avogadro constant had as much; the molar mass of carbon-12 has "
            "20 times less. The charge of the electron had half as much; the magnetic constant has 20 times less.")
def where_the_doubt_went(c):
    x0, u = 5.0, 1.95                                                       # x0 is 1e-10
    for t in range(4):
        c.path([(x0 + u * t, 0.35), (x0 + u * t, 6.15)], color="light", width=0.4, layer=BACK)
        c.label((x0 + u * t, 0.35), f"10^{{{t - 10}}}", pos="below", size="footnotesize", tick=True)
    c.segment((x0 - 0.1, 0.35), (x0 + 3.95 * u, 0.35), width=0.7)
    for i, (old, a, new, b) in enumerate(PAIRS):
        y = 5.75 - 1.4 * i
        p, q = (x0 + u * (math.log10(v) + 10) for v in (a, b))
        c.text((0, y), old, pos="right", gap=0, color=FIXED)
        c.text((0, y - 0.55), new, pos="right", gap=0, color=READ)
        c.circle((p, y), 0.13, fill="white", color=FIXED, width=1.2)
        c.circle((q, y - 0.55), 0.13, fill=READ, color=READ, width=1.0)
        n = math.hypot(q - p, 0.55)
        c.arrow((p + 0.2 * (q - p) / n, y - 0.2 * 0.55 / n), (q - 0.2 * (q - p) / n, y - 0.55 + 0.2 * 0.55 / n), color="muted", width=0.7)
    c.text((x0 + 1.95 * u, -0.45), "relative uncertainty", pos="center")
