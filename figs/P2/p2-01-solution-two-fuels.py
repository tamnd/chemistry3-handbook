"""P2, Chapter 1, fig:eqp-solution-two-fuels. What one kilogram of carbon dioxide takes from the bottle and from the air."""

from _p2_01 import CO2, OXYGEN, SODA, WATER, molar

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

FUELS = [("ethanol", {"C2H6O": 1, "O2": 3}, {"CO2": 2, "H2O": 3}), ("octane", {"C8H18": 2, "O2": 25}, {"CO2": 16, "H2O": 18})]
BARS = []
for name, left, right in FUELS:
    ch.conserved(left, right)
    k = 1000 / (right["CO2"] * molar("CO2")) / 1000
    BARS.append((name, [k * n * molar(s) for s, n in left.items()], [k * n * molar(s) for s, n in right.items()]))
assert [[round(x, 2) for x in b[1] + b[2]] for b in BARS] == [[0.52, 1.09, 1.0, 0.61], [0.32, 1.14, 1.0, 0.46]]
ALT = ("Two pairs of bars in kilograms. Ethanol: 0.52 fuel and 1.09 oxygen give 1.00 carbon dioxide and 0.61 water. "
       "Octane: 0.32 fuel and 1.14 oxygen give 1.00 carbon dioxide and 0.46 water.")


@figure("p2-01-solution-two-fuels", size=(FULL, 2.3), alt=ALT, kind="graph")
def solution_two_fuels(c):
    k, h, x0 = 7.2, 0.62, 1.7
    for i, (name, left, right) in enumerate(BARS):
        y = -2.5 * i
        c.text((x0 - 0.2, y - 0.75), name, pos="left", gap=0)
        for j, (parts, words, colours) in enumerate(((left, ("fuel", "oxygen"), (SODA, OXYGEN)),
                                                     (right, ("carbon dioxide", "water"), (CO2, WATER)))):
            a, b = x0, y - j * (h + 0.22)
            for m, w, colour in zip(parts, words, colours, strict=True):
                c.path([(a, b), (a + k * m, b), (a + k * m, b - h), (a, b - h)], closed=True, color=colour, width=0.9,
                       fill=tint(colour, 0.75))
                c.text((a + k * m / 2, b - h / 2), f"{w} {m:.2f} kg")
                a += k * m
