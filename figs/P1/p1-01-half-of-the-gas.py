"""P1, Chapter 1, fig:ato-half-of-the-gas. Two portions of baking soda in the fire, with every atom counted."""

from collections import Counter

from _p1_01 import MARK

from chb.figlib import FULL, figure
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them
R = 0.3
SODA = (("Na", (-1.05, 0.0)), ("C", (0.0, 0.0)), ("O", (0.0, 0.57)), ("O", (-0.5, -0.29)), ("O", (0.5, -0.29)), ("H", (1.0, -0.5)))
SODIUM = (("Na", (-1.05, 0.0)), ("C", (0.0, 0.0)), ("O", (0.0, 0.57)), ("O", (-0.5, -0.29)), ("O", (0.5, -0.29)),
          ("Na", (1.1, 0.0)))
GAS = (("O", (-0.57, 0.0)), ("C", (0.0, 0.0)), ("O", (0.57, 0.0)))
WATER = (("O", (0.0, 0.12)), ("H", (-0.42, -0.2)), ("H", (0.42, -0.2)))


def count(*groups):
    return Counter(s for g in groups for s, _ in g)


assert count(SODA, SODA) == count(SODIUM, GAS, WATER) and count(SODA, SODA)["C"] == 2


def draw(c, group, at):
    for symbol, (x, y) in group:
        el.atom(c, (at[0] + x, at[1] + y), symbol, 0.24 if symbol == "H" else R)


@figure("p1-01-half-of-the-gas", size=(FULL, 2.2), kind="particles",
        alt="Left, two equal groups of atoms, each with one sodium, one hydrogen, one carbon and three oxygen atoms. An "
            "arrow with the word fire. Right, one group with two sodium, one carbon and three oxygen atoms stays in the "
            "solid, and one molecule of carbon dioxide and one of water fly away. Of two circled carbon atoms one leaves.")
def half_of_the_gas(c):
    for y in (1.0, 3.2):
        draw(c, SODA, (1.4, y))
        c.circle((1.4, y), 0.37, color=MARK, width=1.6)
    c.text((1.4, -0.35), "fresh powder")
    c.arrow((3.3, 2.1), (4.9, 2.1), width=1.6)
    c.text((4.1, 2.5), "fire")
    draw(c, SODIUM, (6.9, 2.1))
    c.circle((6.9, 2.1), 0.37, color=MARK, width=1.6)
    c.text((6.9, -0.35), "stays in the solid")
    c.segment((8.75, -0.5), (8.75, 4.0), color="muted", dash="dashed", width=0.8)
    draw(c, GAS, (10.7, 3.1))
    c.circle((10.7, 3.1), 0.37, color=MARK, width=1.6)
    draw(c, WATER, (10.7, 1.1))
    for y in (3.1, 1.1):
        c.arrow((11.6, y + 0.1), (12.6, y + 0.45), color="muted", width=1.0)
    c.text((10.7, -0.35), "leaves with the gas")
