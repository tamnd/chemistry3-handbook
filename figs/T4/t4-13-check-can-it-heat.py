"""T4, Chapter 13: a check question about four pairs of streams"""

from _t4_13 import arrow, ENERGY, figure, firm, FULL, MASS, page, says, words

H = 2.3


@figure("t4-13-check-can-it-heat", size=(FULL, H), kind="drawing",
        alt="Four pairs. A: furnace gas of 300 °C and water that shall go from 15 to 90 °C. B: cooling water of 35 °C and radiators of 60 °C. C: steam of 150 °C and juice that boils at 105 °C. D: hot water of 90 °C and steam of 130 °C.")
def f(c):
    page(c, FULL, H)
    rows = (("A", "furnace gas, 300 °C", "warm water from 15 to 90 °C"), ("B", "cooling water, 35 °C", "keep radiators at 60 °C"), ("C", "steam, 150 °C", "boil water off sugar juice at 105 °C"),
            ("D", "hot water, 90 °C", "make steam of 130 °C"))
    for k, (name, give, take) in enumerate(rows):
        y = 5.15 - 1.2 * k
        words(c, 0.35, y, name)
        firm(c, 2.9, y, give, ENERGY, 4.2, 0.8)
        firm(c, 10.2, y, take, MASS, 5.9, 0.8)
        arrow(c, [(5.1, y), (7.15, y)], "energy", dash="dashed")
        words(c, 6.1, y + 0.33, "?")
    says(c, 13.3, 0.4, "invented")
