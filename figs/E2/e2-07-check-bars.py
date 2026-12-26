"""E2, Chapter 7: three invented waters as columns of charge."""

from _e2_07 import BACK, FINE, FULL, figure, page, pair, words

H = 2.75
WATERS = (
    ("P", 2.9, (("Ca", 2.0), ("Mg", 0.5), ("Na", 0.1)), (("HCO3", 2.4), ("SO4", 0.1), ("Cl", 0.1))),
    ("Q", 7.15, (("Na", 1.6), ("Mg", 0.3), ("Ca", 0.1)), (("Cl", 1.8), ("SO4", 0.2))),
    ("R", 11.3, (("Na", 0.5), ("Ca", 0.3), ("K", 0.1)), (("HCO3", 0.4), ("Cl", 0.2), ("SO4", 0.1))),
)


@figure("e2-07-check-bars", size=(FULL, H), kind="drawing",
        alt="Three pairs of columns on one scale. P: calcium 2.0, magnesium 0.5, sodium 0.1, and hydrogencarbonate 2.4, sulfate 0.1, chloride 0.1. Q: sodium 1.6, magnesium 0.3, calcium 0.1, and chloride 1.8, sulfate 0.2. R: calcium 0.3, sodium 0.5, potassium 0.1, and hydrogencarbonate 0.4, chloride 0.2, sulfate 0.1. In R the right column is lower than the left one.")
def draw(c):
    page(c, FULL, H)
    PER = 1.8
    for k in range(16):
        y = 1.0 + PER * k / 5
        c.segment((0.95, y), (13.3, y), color="light" if k % 5 else "muted", width=0.5, layer=BACK)
        if k % 5 == 0:
            words(c, 0.8, y, str(k // 5), pos="left", size=FINE)
    words(c, 0.1, 6.78, "mmol of charge in a litre, one line for each 0.2", pos="right")
    for name, x, plus, minus in WATERS:
        pair(c, x, 1.0, 1.1, plus, minus, PER, least=0.4)
        words(c, x, 0.2, r"\large " + name)
