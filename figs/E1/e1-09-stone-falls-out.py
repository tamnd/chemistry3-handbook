"""E1, Chapter 9, fig:scl-falls-out. Hard water before and after it gets hot: the gas leaves and the stone stays."""

from _e1 import page, water
from _e1_09 import bicarbonate, calcium, crystal, gas, quad

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

LEFT, RIGHT = {"Ca^2+": 1, "HCO3^-": 2}, {"CaCO3": 1, "CO2": 1, "H2O": 1}
ch.equation(LEFT, RIGHT)                                 # it fails when an atom or a charge is lost
START, TIMES = {"Ca": 3, "HCO3": 6}, 2                   # two of the three calcium ions fall out
END = {"Ca": START["Ca"] - TIMES, "HCO3": START["HCO3"] - 2 * TIMES, "pairs": TIMES, "CO2": TIMES}
assert END == {"Ca": 1, "HCO3": 2, "pairs": 2, "CO2": 2}


@figure("e1-09-stone-falls-out", size=(FULL, 2.5), kind="particles",
        alt="Two glasses of water as particles. Left, cold: three calcium ions and six hydrogencarbonate ions swim in the water. Right, hot: "
            "two calcium ions and two carbonate ions sit together as a solid on the floor, two molecules of carbon dioxide leave the "
            "water, and one calcium ion with two hydrogencarbonate ions still swims.")
def falls(c):
    page(c, FULL, 2.5)
    for x, words in ((0.2, "cold hard water"), (7.5, "hot")):
        water(c, x, 0.2, x + 5.7, 4.4)
        c.path([(x, 5.3), (x, 0.2), (x + 5.7, 0.2), (x + 5.7, 5.3)], color="ink", width=1.2)
        c.text((x + 2.85, 6.0), words)
    for p in ((1.0, 1.0), (3.3, 2.4), (4.9, 3.6)):
        calcium(c, p)
    for p in ((2.3, 1.2), (4.0, 1.1), (1.1, 2.5), (2.2, 3.5), (5.1, 2.1), (3.55, 3.75)):
        bicarbonate(c, p)
    c.arrow((6.15, 2.4), (7.25, 2.4), width=1.6)
    crystal(c, 9.3, 0.62, 2, 2)
    calcium(c, (12.2, 1.3))
    bicarbonate(c, (8.3, 2.7))
    bicarbonate(c, (12.0, 3.3))
    for p, t in (((10.2, 4.95), 20), ((11.4, 5.35), -25)):
        gas(c, p, 0.24, t)
    c.arrow((10.1, 3.1), (10.2, 4.5), color="muted", width=1.0)
    c.text((8.0, 5.05), "gas", pos="right", gap=0)
    c.text((7.7, 0.85), "stone", pos="right", gap=0)
