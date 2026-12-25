"""S15, Tables, fig:s15-map. A card to cut out: the whole map, and under it the way through an equation."""

import math

from _s15 import COUNTS, GREY, MARK, STRUT, box, link, page
from _s15_10 import place, road, words

from chb.figlib import FULL, figure

H = 3.6


@figure("s15-99-map", size=(FULL, H), kind="map",
        alt="A card with a dashed border. On top the moles in the middle. To the left the mass: times M, divided by M. To the right the number of particles: times and divided by the Avogadro constant. "
            "Below on the left the volume of a gas: times and divided by the molar volume. Below on the right the volume of a solution: divided and times the concentration c. Under a line the way through an "
            "equation: grams of A, divided by M of A, moles of A, times the large number of B over the large number of A, moles of B, times M of B, grams of B.")
def draw(c):
    page(c, FULL, H)
    top = 2.54 * H
    c.rounded_rect(0.12, 0.12, 13.34, top - 0.12, 0.25, color="muted", width=0.9, dash="dashed")
    y = top - 1.0
    n = place(c, 6.73, y, ["moles", "$n$"], strong=True)
    road(c, n, place(c, 1.8, y, ["mass", "$m$ in g"]), r"\times\,M", r"\div\,M")
    road(c, n, place(c, 11.66, y, ["particles", "$N$"]), r"\times\,N_\mathrm{A}", r"\div\,N_\mathrm{A}")
    a, b = place(c, 3.2, y - 2.85, ["volume of a gas", "$V$ in L"], w=3.7), place(c, 10.2, y - 2.85, ["volume of a solution", "$V$ in L"], w=4.2)
    for q, s, there, back in ((a, -1, r"\times\,V_\mathrm{m}", r"\div\,V_\mathrm{m}"), (b, 1, r"\div\,c", r"\times\,c")):
        p0, p1 = (6.73 + 0.75 * s, y - 0.9), (q[0] - 0.2 * s, y - 2.0)
        d = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        u, v = -(p1[1] - p0[1]) / d * 0.2, (p1[0] - p0[0]) / d * 0.2
        c.arrow((p0[0] + u, p0[1] + v), (p1[0] + u, p1[1] + v), color=MARK, width=1.1)
        c.arrow((p1[0] - u, p1[1] - v), (p0[0] - u, p0[1] - v), color=MARK, width=1.1)
        m = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
        for sign, t in ((1, there), (-1, back)):
            c.label((m[0] + u * sign * 1.3, m[1] + v * sign * 1.3), t, pos="right" if u * sign > 0 else "left", gap=9 if "V_" in t and sign < 0 else 3, color=MARK)
    words(c, 3.2, y - 3.72, r"25 °C and 1 bar: $V_\mathrm{m} = 24.79$ L/mol", color="mutedtext")
    words(c, 10.2, y - 3.72, r"$c$ in mol/L", color="mutedtext")
    line = y - 4.1
    c.segment((0.4, line), (13.06, line), color="muted", width=0.6)
    c.text((0.5, line - 0.36), STRUT + r"Through an equation, $a\,\mathrm{A} \to b\,\mathrm{B}$", pos="right", gap=0)
    up, low = line - 1.15, line - 2.85
    gram = [box(c, x, up, 3.0, 0.8, [w], GREY) for x, w in ((2.2, "grams of A"), (11.26, "grams of B"))]
    mole = [box(c, x, low, 3.0, 0.8, [w], MARK, strong=True) for x, w in ((2.2, "moles of A"), (11.26, "moles of B"))]
    link(c, gram[0], mole[0])
    link(c, mole[1], gram[1])
    link(c, mole[0], mole[1], colour=COUNTS)
    c.label((2.4, (up + low) / 2), r"{\div}\,M_\mathrm{A}", pos="right", color=MARK)
    c.label((11.06, (up + low) / 2), r"{\times}\,M_\mathrm{B}", pos="left", color=MARK)
    c.label((6.73, low + 0.55), r"{\times}\,\frac{b}{a}", pos="center", color=COUNTS, size="large")
    c.text((6.73, low - 0.62), STRUT + "the large numbers of the equation", color="mutedtext")
