"""P2, Chapter 1, fig:eqp-ten-grams. Ten grams of ethanol: what the flame takes and what it gives."""

from _p2_01 import CO2, OXYGEN, SALT, WATER, molar

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

LEFT, RIGHT = {"C2H6O": 1, "O2": 3}, {"CO2": 2, "H2O": 3}
ch.conserved(LEFT, RIGHT)
XI = 10.0 / molar("C2H6O")
M = {s: n * XI * molar(s) for s, n in {**LEFT, **RIGHT}.items()}
assert {s: round(m, 1) for s, m in M.items()} == {"C2H6O": 10.0, "O2": 20.8, "CO2": 19.1, "H2O": 11.7}
ALT = ("Two bars of the same length, 30.8 g. In: ethanol 10.0 g and oxygen from the air 20.8 g. Out: carbon dioxide "
       "19.1 g and water 11.7 g.")


@figure("p2-01-ten-grams", size=(FULL, 1.45), alt=ALT, kind="graph")
def ten_grams(c):
    k, h = 0.44, 1.0
    for y, words, side in ((1.35, "in", (("C2H6O", SALT, "ethanol"), ("O2", OXYGEN, "oxygen from the air"))),
                           (0, "out", (("CO2", CO2, "carbon dioxide"), ("H2O", WATER, "water")))):
        c.text((0, y + h / 2), words, pos="right", gap=0)
        x = 1.0
        for s, colour, name in side:
            w = k * M[s]
            c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color=colour, width=0.9,
                   fill=tint(colour, 0.75))
            c.text((x + w / 2, y + h / 2 + 0.22), name)
            c.text((x + w / 2, y + h / 2 - 0.22), f"{M[s]:.1f} g")
            x += w
