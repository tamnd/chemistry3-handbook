"""S15, Chapter 10, fig:lit-summary-whole-map. The whole map of S15: four roads that meet in the moles."""

import math

from _s15 import MARK, page
from _s15_10 import place, road, words

from chb.figlib import FULL, figure


@figure("s15-10-summary-whole-map", size=(FULL, 2.85), kind="map",
        alt="The map of the volume. In the middle the moles, n. Left the mass: times M, divided by M. Right the number of particles: times and divided by the Avogadro constant. Below on the left the volume of a gas: times and divided by the volume of one mole. Below on the right a solution: the volume times the amount concentration c gives the moles.")
def draw(c):
    page(c, FULL, 2.85)
    n = place(c, 6.73, 5.75, ["moles", "$n$"], strong=True)
    road(c, n, place(c, 1.5, 5.75, ["mass", "$m$ in g"]), r"\times\,M", r"\div\,M")
    road(c, n, place(c, 11.96, 5.75, ["particles", "$N$"]), r"\times\,N_\mathrm{A}", r"\div\,N_\mathrm{A}")
    a, b = place(c, 3.2, 1.6, ["volume of a gas", "$V$ in L"], new=True, w=3.7), place(c, 10.2, 1.6, ["volume of a solution", "$V$ in L"], w=4.2)
    for q, s, there, back in ((a, -1, r"\times\,V_\mathrm{m}", r"\div\,V_\mathrm{m}"), (b, 1, r"\div\,c", r"\times\,c")):
        p0, p1 = (6.73 + 0.75 * s, 4.8), (q[0] - 0.2 * s, 2.55)
        d = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        u, v = -(p1[1] - p0[1]) / d * 0.2, (p1[0] - p0[0]) / d * 0.2
        c.arrow((p0[0] + u, p0[1] + v), (p1[0] + u, p1[1] + v), color=MARK, width=1.1)
        c.arrow((p1[0] - u, p1[1] - v), (p0[0] - u, p0[1] - v), color=MARK, width=1.1)
        m = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
        for sign, t in ((1, there), (-1, back)):
            right = u * sign > 0
            c.label((m[0] + u * sign * 1.3, m[1] + v * sign * 1.3), t, pos="right" if right else "left", gap=3, color=MARK)
    words(c, 3.2, 0.5, r"25 °C and 1 bar: $V_\mathrm{m} = 24.79$ L/mol", color="mutedtext")
    words(c, 10.2, 0.5, r"$c$ in mol/L", color="mutedtext")
