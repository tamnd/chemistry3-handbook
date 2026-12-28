"""T4, Chapter 12, Section 6. The energy for one litre of methanol from carbon dioxide."""

import os
import sys

from _t4_12 import ENERGY, FULL, GAS, GREY, HYDROGEN, LITRE, METHANOL, RIGHT, TONNE, figure, page, says, words

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "T1"))
from _t1_sankey import Bands  # noqa: E402

H = 2.7
IN = LITRE * TONNE["h2"] * HYDROGEN                                              # kWh for a litre
GASEOUS = LITRE * 3 * -GAS["H2O"][0] / METHANOL / 3.6                            # heat of the hydrogen
FUEL = LITRE * 638.5 / METHANOL / 3.6                                            # liquid methanol, water as a gas
assert (round(IN, 2), round(IN - GASEOUS, 2), round(GASEOUS - FUEL, 1), round(FUEL, 2)) == (7.47, 2.49, 0.6, 4.38)


@figure("t4-12-energy-of-one-litre", size=(FULL, H), kind="graph",
        alt="A picture of bands whose width is the energy. 7.5 kilowatt hours of electricity come in from the left. 2.5 leave as heat at the electrolyser. 5.0 go on as hydrogen. 0.6 leave as heat at the reactor. 4.4 are left in one litre of methanol. A thin line for carbon dioxide comes into the reactor from below with the number 0.")
def way(c):
    page(c, FULL, H)
    s = Bands(c, per_cm=2.3)
    y = 3.9
    s.band((0.2, y), (3.6, y), IN, "#1D4ED8")
    top = y + s.wide(IN) / 2
    a, b = top - s.wide(GASEOUS) / 2, top - s.wide(FUEL) / 2
    s.band((3.6, a), (8.3, a), GASEOUS, "#0D9488")
    s.band((3.6, top - s.wide(GASEOUS) - s.wide(IN - GASEOUS) / 2), (6.0, 1.05), IN - GASEOUS, ENERGY)
    s.band((8.3, b), (12.1, b), FUEL, RIGHT)
    s.band((8.3, top - s.wide(FUEL) - s.wide(GASEOUS - FUEL) / 2), (10.6, 2.3), GASEOUS - FUEL, ENERGY)
    for x in (3.6, 8.3):
        c.segment((x, 2.1), (x, 5.75), width=2.4)
    words(c, 3.6, 6.05, "electrolyser")
    words(c, 8.3, 6.05, "reactor")
    words(c, 1.9, y, ["electricity", f"{IN:.1f} kWh"])
    words(c, 5.95, a, ["hydrogen", f"{GASEOUS:.1f}"])
    words(c, 10.2, b, ["one litre of methanol", f"{FUEL:.1f}"])
    words(c, 6.1, 1.05, f"{IN - GASEOUS:.1f} as heat", pos="right", colour=ENERGY)
    words(c, 10.7, 2.3, f"{GASEOUS - FUEL:.1f} as heat", pos="right", colour=ENERGY)
    c.path([(8.3, 0.75), (8.3, 2.0)], color=GREY, width=1.6, arrow="->")
    words(c, 8.45, 0.95, "carbon dioxide: 0", pos="right", colour="mutedtext")
    says(c, 13.3, 0.3, "computed, with 50 kWh for 1 kg of hydrogen")
