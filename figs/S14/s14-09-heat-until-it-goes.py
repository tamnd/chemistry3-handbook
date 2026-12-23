"""S14, Chapter 9, fig:gec-heat-until-it-goes. Water at three temperatures. The moving figure is interactive/heat-until-it-goes."""

import math

from _s14 import page
from _s14_09 import HOLD, packed, waters

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

START = {"H2O": 16}
HOT_GAS = {"H2O": 12, "H2": 4, "O2": 2}
assert ch.conserved(START, HOT_GAS)


def broken(t):
    """The share of broken molecules at t degrees Celsius and 1 atm, for H2O = H2 + 1/2 O2 with a free energy of 250 - 0.0575 T kJ/mol."""
    big = math.exp(-(250.0 - 0.0575 * (t + 273.15)) / (0.008314462 * (t + 273.15)))
    low, high = 0.0, 1.0
    for _ in range(60):
        a = (low + high) / 2
        low, high = (a, high) if a / (1 - a) * math.sqrt(a / 2 / (1 + a / 2)) < big else (low, a)
    return a


assert [round(100 * broken(t), n) for t, n in ((1000, 3), (1500, 2), (2000, 1), (2500, 1), (3000, 0))] == [0.002, 0.16, 1.9, 8.8, 24]
R = 0.2
BOXES = ((20, START, "liquid", "liquid, all whole", 2), (150, START, "gas", "gas, all whole", 5), (3000, HOT_GAS, "gas", "gas, 24 of 100 broken", 9))


@figure("s14-09-heat-until-it-goes", size=(FULL, 2.2), kind="particles",
        alt="Three boxes, each with the atoms of 16 water molecules. At 20 °C the molecules touch and are whole. At 150 °C they are far apart and whole. At 3000 °C "
            "twelve are whole, and four hydrogen and two oxygen molecules have formed from the other four.")
def heating(c):
    page(c, FULL, 2.2)
    for k, (t, inside, state, words, seed) in enumerate(BOXES):
        x = 0.2 + 4.5 * k
        vessel = ch.box(c, x, 1.0, x + 4.05, 4.7)
        if state == "liquid":
            places = packed((x + 0.4, 1.4, x + 3.65, 2.9), 0.6, seed)
            assert len(places) == inside["H2O"]
            waters(c, places, R, seed)
        else:
            ch.fill(c, vessel, inside, r=R, state=state, seed=seed, show="none", gap=0.17)
        c.text((x + 2.02, 5.15), f"{t} °C", color=HOLD)
        c.text((x + 2.02, 0.5), words, size="small")
