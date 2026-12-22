"""P1, Chapter 3, fig:lim-three-views-foam. Glass 3, its particles before and after, and the equation as a recipe."""

from _p1_03 import ACID, BEND, CO2, FOAM, SODA, SODA_G, gas, molar, tumbler

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib.particles import Vessel

COLOURS = "real"

ALT = ("Three panels. What you see: a wide open glass that foams. What the particles do: three hydrogencarbonate ions "
       "and three hydrogen ions before, three molecules of carbon dioxide and three of water after. What the symbols "
       "say: 3 NaHCO3 and one C6H8O7 for 3 CO2; 2.00 g and 1.525 g give 1.048 g.")
O = 0.78
SHAPES = {"HCO3-": [("C", 0, 0), ("O", 0, O), ("O", -0.866 * O, -0.5 * O), ("O", 0.866 * O, -0.5 * O),
                    ("H", 0.866 * O + 0.62, -0.5 * O + 0.24)]}


@figure("p1-03-three-views-foam", size=(FULL, 2.3), panels=3, alt=ALT, kind="three-views")
def three_views_foam(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    tumbler(see, 5, 0.9, w=6.0, h=7.6, level=0.36, foam=3.3, bubbles=20, seed=4, k=2.8)

    before, after = {"H+": 3, "HCO3-": 3}, {"CO2": 3, "H2O": 3}
    ch.conserved(before, after)
    ch.fill(do, Vessel((0.3, 5.5, 9.7, 8.7)), before, r=0.5, seed=6, shapes=SHAPES, gap=0.2)
    ch.fill(do, Vessel((0.3, 0.3, 9.7, 3.6)), after, r=0.5, seed=3, gap=0.2)
    do.segment((0, 4.55), (10, 4.55), color="light", width=0.8)
    do.text((0.35, 9.1), "before", pos="right", gap=0, color="mutedtext")
    do.text((0.35, 4.05), "after", pos="right", gap=0, color="mutedtext")

    acid_g = FOAM[0]["C6H8O7"] * SODA_G / molar("NaHCO3") / FOAM[0]["NaHCO3"] * molar("C6H8O7")
    assert round(acid_g, 3) == round(BEND, 3) == 1.525 and round(gas(3), 3) == 1.048
    y = 8.4
    for s, n, g, colour in (("NaHCO3", 3, "2.00", SODA), ("C6H8O7", 1, "1.525", ACID), ("CO2", 3, "1.048", CO2)):
        if s == "CO2":
            symbols.arrow((1.0, y + 0.35), (1.0, y - 0.85))
            y -= 2.0
        symbols.label((0.4, y), f"{n}\\,{ch.tex(s)}", pos="right", gap=0, color=colour)
        symbols.text((9.6, y), f"{g} g", pos="left", gap=0)
        y -= 1.7
    symbols.text((0.4, 0.9), "and water and a salt", pos="right", gap=0, color="mutedtext")
