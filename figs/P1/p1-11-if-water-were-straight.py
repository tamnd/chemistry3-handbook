"""P1, Chapter 11, fig:sha-if-water-were-straight. The boiling temperatures of six small molecules against their mass."""

import math

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

# From the NIST Chemistry WebBook. Ammonia and carbon dioxide are computed at 1.01325 bar from the equation of Antoine there,
# and carbon dioxide does not boil at this pressure: the solid turns into a gas.
AMMONIA = 1113.928 / (4.86886 - math.log10(1.01325)) + 10.409
DRY_ICE = 1301.679 / (6.81228 - math.log10(1.01325)) + 3.494
assert round(AMMONIA, 1) == 239.5 and round(DRY_ICE, 1) == 194.7
# (formula, molar mass in g/mol, temperature in K, polar)
ROWS = [("CH_4", 16.04, 111, False), ("NH_3", 17.03, AMMONIA, True), ("H_2O", 18.02, 373.2, True), ("H_2S", 34.08, 212.9, True),
        ("CO_2", 44.01, DRY_ICE, False), ("CS_2", 76.14, 319, False)]


@figure("p1-11-if-water-were-straight", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="The temperature at which six substances become a gas, against the mass of the molecule. Methane, ammonia and water have "
            "nearly the same mass, and lie at 111, 240 and 373 kelvin. Hydrogen sulfide and carbon dioxide are heavier and lie at 213 "
            "and 195 kelvin. Carbon disulfide is four times as heavy as water, not polar, and lies at 319 kelvin.")
def if_water_were_straight(c):
    f = ph.Frame(c, (0, 90), (60, 420))
    f.axes("M", "T", "g/mol", "K", xticks=[0, 20, 40, 60, 80], yticks=[100, 200, 300, 400], grid=False)
    c.path([(0, 293), (88, 293)], color="muted", width=0.9, dash="dashed")
    c.text((60, 293), "a warm room, 293 K", pos="below", color="mutedtext", gap=2)
    for name, mass, kelvin, polar in ROWS:
        c.point((mass, kelvin), r=3.0, hollow=not polar, color="accent" if polar else "ink")
        c.label((mass, kelvin), r"\mathrm{" + name + "}", pos="right", gap=5)
