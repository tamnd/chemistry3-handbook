"""F1, Chapter 3, fig:bal-adding-reactions. Two columns are subtracted, and their heats with them."""

from fractions import Fraction as F

from _f1_03 import BLUE, GREEN, RED, check, grid

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

SPECIES = ("C", "O2", "CO", "CO2")
ONE, TWO = (-1, -1, 0, 1), (0, F(-1, 2), -1, 1)
THREE = tuple(a - b for a, b in zip(ONE, TWO, strict=True))
for nu in (ONE, TWO, THREE):
    check(SPECIES, nu, ("C", "O"))
assert THREE == (-1, F(-1, 2), 1, 0)
assert round(-393.5 + 283.0, 1) == -110.5


@figure("f1-03-adding-reactions", size=(FULL, 2.4), kind="drawing",
        alt="Three columns of numbers for carbon, oxygen, carbon monoxide and carbon dioxide. The burning of carbon, -1 -1 0 1, minus the burning of "
            "carbon monoxide, 0 -1/2 -1 1, is -1 -1/2 1 0. Under them the heats: -393.5 minus -283.0 is -110.5 kJ/mol.")
def adding_reactions(c):
    xs = (3.0, 9.0, 15.0)
    for x, nu, word, heat in zip(xs, (ONE, TWO, THREE), ("carbon burns to $\\mathrm{CO_2}$", "$\\mathrm{CO}$ burns to $\\mathrm{CO_2}$",
                                                       "carbon burns to $\\mathrm{CO}$"), ("-393.5", "-283.0", "-110.5"), strict=True):
        last = x == xs[2]
        grid(c, (x, 5.0), [[v] for v in nu], dy=0.92, shade={(3, 0): RED} | ({(2, 0): GREEN} if last else {}))
        c.text((x, 6.2), word, pos="center")
        c.label((x, 0.9), heat, pos="center", color=BLUE)
    for i, s in enumerate(SPECIES):
        c.label((1.2, 5.0 - 0.92 * i), ch.tex(s), pos="left", gap=0)
    for y in (3.6, 0.9):
        c.label((6.0, y), "-", pos="center")
        c.label((12.0, y), "=", pos="center")
    c.text((16.4, 0.9), "kJ/mol", pos="right", gap=0, color=BLUE)
    c.view(-0.4, 18.4, 0.3, 6.6)
