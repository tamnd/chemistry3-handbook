"""E2, Chapter 7: four invented waters as columns of charge."""

from _e2_07 import BACK, FINE, FULL, figure, page, pair, words

H = 2.85
WATERS = (
    ("A", 2.4, (("Na", 4.0), ("Ca", 0.5)), (("Cl", 4.0), ("HCO3", 0.5))),
    ("B", 5.55, (("Ca", 3.0), ("Mg", 0.5), ("Na", 0.1)), (("HCO3", 3.4), ("SO4", 0.1), ("Cl", 0.1))),
    ("C", 8.75, (("Ca", 5.0), ("Mg", 1.0), ("Na", 0.3)), (("SO4", 5.0), ("HCO3", 1.0), ("Cl", 0.3))),
    ("D", 11.8, (("Ca", 0.3), ("Na", 0.2), ("Mg", 0.1)), (("HCO3", 0.5), ("Cl", 0.1))),
)


@figure("e2-07-check-rock", size=(FULL, H), kind="graph",
        alt="Four pairs of columns on one scale. A: sodium 4.0, calcium 0.5, and chloride 4.0, hydrogencarbonate 0.5. B: calcium 3.0, magnesium 0.5, sodium 0.1, and hydrogencarbonate 3.4, sulfate 0.1, chloride 0.1. C: calcium 5.0, magnesium 1.0, sodium 0.3, and sulfate 5.0, hydrogencarbonate 1.0, chloride 0.3. D: calcium 0.3, sodium 0.2, magnesium 0.1, and hydrogencarbonate 0.5, chloride 0.1.")
def draw(c):
    page(c, FULL, H)
    PER = 0.86
    for k in range(7):
        y = 1.0 + PER * k
        c.segment((0.95, y), (13.3, y), color="light", width=0.6, layer=BACK)
        words(c, 0.8, y, str(k), pos="left", size=FINE)
    words(c, 0.1, 6.9, "mmol of charge in a litre", pos="right")
    for name, x, plus, minus in WATERS:
        pair(c, x, 1.0, 0.95, plus, minus, PER, least=0.33)
        words(c, x, 0.2, r"\large " + name)
