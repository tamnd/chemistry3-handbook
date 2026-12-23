"""P3, Chapter 7, fig:pot-opening-three-cylinders. Half a litre and half a litre do not make a litre."""

from _p3 import page
from _p3_07 import ALCOHOL, MASS_A, MASS_B, MIXED, WATER, cylinder, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-07-opening-three-cylinders", size=(FULL, 2.9), kind="drawing",
        alt="Three measuring cylinders of one litre. The first holds 500 mL of water, 499.1 g. The second holds 500 mL of "
            "alcohol, 394.7 g. The third holds the mixture, 893.8 g, and its surface stands at 965 mL. A dashed line marks "
            "the full litre, 35 mL higher.")
def opening(c):
    page(c, FULL, 2.9)
    y, h, w = 1.15, 5.2, 1.35
    top = y + h
    cylinder(c, 1.6, y, w, h, [(500, WATER)], marks=(500, 1000))
    cylinder(c, 5.0, y, w, h, [(500, ALCOHOL)], marks=(500, 1000))
    words(c, (3.45, 3.2), "$+$")
    c.arrow((6.9, 3.2), (8.3, 3.2), width=1.2)
    words(c, (7.6, 3.2), "mixed", pos="above", gap=2)
    at = cylinder(c, 9.6, y, w, h, [(MIXED, "#5F6B78")])
    c.segment((8.75, top), (11.2, top), color="ink", width=0.8, dash="dashed")
    words(c, (11.2, top), "1000 mL", pos="right", gap=2)
    c.segment((10.3, at), (11.2, at), color="ink", width=0.8)
    words(c, (11.2, at - 0.22), "965 mL", pos="right", gap=2)
    words(c, (11.35, 5.35), "35 mL are gone", pos="right", gap=0)
    for x, name, m in ((1.6, "water", MASS_A), (5.0, "alcohol", MASS_B), (9.6, "the mixture", MASS_A + MASS_B)):
        words(c, (x, 0.72), name)
        words(c, (x, 0.28), f"{m:.1f} g", color="mutedtext")
