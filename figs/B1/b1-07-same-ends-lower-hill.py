"""B1, Chapter 7, fig:enz-same-ends. One reaction with and without an enzyme: the same ends, a lower top. Drawn, not measured."""

from _b1 import RIGHT, STRUT, page
from _b1_07 import GREY, frame, way
from chb.figlib import FULL, figure

SLOW = [(0, 0), (4.4, 90), (8.8, -15)]                     # way in cm, energy in kJ/mol
FAST = [(0, 0), (2.1, -12), (4.4, 45), (8.8, -15)]


@figure("b1-07-same-ends-lower-hill", size=(FULL, 2.7), kind="graph",
        alt="Energy against the way of the reaction. Both curves begin at the same height S and end at the same lower height P. The grey curve without "
            "an enzyme goes over a high top. The green curve with the enzyme goes through a small valley ES and over a lower top. At the left and at the "
            "right an arrow of the same length shows by how much the climb is shorter.")
def draw(c):
    page(c, FULL, 2.7)
    def at(x, e):
        return 2.4 + x, 1.9 + 0.045 * e
    frame(c, 0.6, 0.75, 12.6, 5.85)
    for (a, b), side in (((1.3, 2.4), "S"), ((11.2, 12.3), "P")):
        y = at(0, 0 if side == "S" else -15)[1]
        c.segment((a, y), (b, y), color="ink", width=1.6)
        c.label(((a + b) / 2, y), r"\mathrm{%s}" % side, pos="below", gap=4)
    c.path(way(SLOW, at), color=GREY, width=1.8)
    c.path(way(FAST, at), color=RIGHT, width=2.2)
    c.label(at(2.1, -12), r"\mathrm{ES}", pos="below", color=RIGHT, gap=4)
    high, low = at(0, 90)[1], at(0, 45)[1]
    for y in (high, low):
        c.segment((1.6, y), (12.0, y), color="muted", width=0.7, dash="dotted")
    for x in (1.85, 11.75):
        c.arrow((x, high), (x, low), color="accent", width=1.6)
        c.arrow((x, at(0, 0 if x < 5 else -15)[1]), (x, low), color=RIGHT, width=1.3)
    c.text((1.95, (high + low) / 2), STRUT + "shorter", pos="right", color="accent", gap=3)
    c.text((11.65, (high + low) / 2), STRUT + "by the same", pos="left", color="accent", gap=3)
    c.text((7.05, high + 0.02), STRUT + "in water", pos="above", color=GREY, gap=3)
    c.text((7.45, low - 0.75), STRUT + "with the enzyme", pos="below", color=RIGHT, gap=3)
