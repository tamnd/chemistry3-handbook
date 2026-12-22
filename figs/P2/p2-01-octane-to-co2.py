"""P2, Chapter 1, fig:eqp-octane-to-co2. One kilogram of octane: the masses in and out, and the gas beside the bottle."""

from _p2_01 import CO2, OXYGEN, WATER, molar

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

FUEL = "#5B4A2F"
ch.conserved({"C8H18": 2, "O2": 25}, {"CO2": 16, "H2O": 18})
XI = 1000 / molar("C8H18") / 2                                               # mol
M = {"C8H18": 1.0, "O2": 25 * XI * molar("O2") / 1000, "CO2": 16 * XI * molar("CO2") / 1000,
     "H2O": 18 * XI * molar("H2O") / 1000}                                   # kg
assert {s: round(m, 2) for s, m in M.items()} == {"C8H18": 1.0, "O2": 3.5, "CO2": 3.08, "H2O": 1.42}
VOLUME = 16 * XI * 8.314462618 * 298.15 / 1e5                                # m^3
EDGE = VOLUME ** (1 / 3)
assert round(VOLUME, 2) == 1.74 and round(EDGE, 1) == 1.2
LITRES = 1 / 0.70                                                            # L of octane, 0.70 g/mL (PubChem)
assert round(LITRES, 1) == 1.4
ALT = ("Two bars of equal length, 4.50 kg. In: octane 1.00 kg and oxygen from the air 3.50 kg. Out: carbon dioxide "
       "3.08 kg and water 1.42 kg. Below, a small bottle with 1.4 litres of fuel beside a cube of gas with edges "
       "of 1.2 metres.")


def bar(c, x, y, h, parts, k):
    for species, colour, words in parts:
        w = k * M[species]
        c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color=colour, width=0.9,
               fill=tint(colour, 0.75))
        c.text((x + w / 2, y + h / 2 + 0.22), words)
        c.text((x + w / 2, y + h / 2 - 0.22), f"{M[species]:.2f} kg")
        x += w


@figure("p2-01-octane-to-co2", size=(FULL, 3.5), alt=ALT, kind="drawing")
def octane_to_co2(c):
    k, h = 3.0, 1.0
    c.text((0, 5.9), "in", pos="right", gap=0)
    bar(c, 1.0, 5.4, h, [("C8H18", FUEL, "octane"), ("O2", OXYGEN, "oxygen from the air")], k)
    c.text((0, 4.5), "out", pos="right", gap=0)
    bar(c, 1.0, 4.0, h, [("CO2", CO2, "carbon dioxide"), ("H2O", WATER, "water")], k)

    s, e = 2.05, EDGE                                                        # cm on the page for 1 m
    a, d = s * e, 0.36 * s * e
    x = 8.4
    c.segment((0.6, 0), (15.6, 0), color="muted", width=0.8)
    front = [(x, 0), (x + a, 0), (x + a, a), (x, a)]
    c.path(front, closed=True, color=CO2, width=1.0, fill=tint(CO2, 0.88))
    c.path([(x, a), (x + d, a + d), (x + a + d, a + d), (x + a, a)], closed=True, color=CO2, width=1.0, fill=tint(CO2, 0.94))
    c.path([(x + a, 0), (x + a + d, d), (x + a + d, a + d), (x + a, a)], closed=True, color=CO2, width=1.0,
           fill=tint(CO2, 0.8))
    c.label((x + a / 2, a / 2), ch.tex("CO2"), pos="center", color=CO2)
    c.text((x + a / 2, -0.35), "1.2 m")
    r = 0.05 * s                                                             # a bottle of 10 cm width
    top = LITRES / 1000 / (3.14159 * 0.05 ** 2) * s                          # its height for 1.4 L
    bx = 6.6
    c.path([(bx - r, 0), (bx + r, 0), (bx + r, top), (bx + 0.35 * r, top + 0.08), (bx + 0.35 * r, top + 0.16),
            (bx - 0.35 * r, top + 0.16), (bx - 0.35 * r, top + 0.08), (bx - r, top)], closed=True, color=FUEL, width=0.9,
           fill=tint(FUEL, 0.4))
    c.text((bx - 0.35, 0.3), "the fuel, 1.4 L", pos="left", gap=0)
