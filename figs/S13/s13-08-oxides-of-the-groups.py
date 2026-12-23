"""S13, Chapter 8, fig:men-oxides-of-the-groups. The highest oxide of each column, and the oxygen for two atoms."""

from _s13 import page
from _s13_08 import LINE, OXIDE, SEVEN, f, pile

from chb.figlib import FILL, FULL, figure, tint

PATTERN = ("R2O", "RO", "R2O3", "RO2", "R2O5", "RO3", "R2O7")


@figure("s13-08-oxides-of-the-groups", size=(FULL, 3.4), kind="drawing",
        alt="A table with seven columns. The patterns are R2O, RO, R2O3, RO2, R2O5, RO3 and R2O7. The first row has Li2O, BeO, B2O3, CO2 and "
            "N2O5, and no entry for oxygen and fluorine. The second row has Na2O, MgO, Al2O3, SiO2, P2O5, SO3 and Cl2O7. Below, columns of red "
            "balls show the oxygen for two atoms: 1, 2, 3, 4, 5, 6 and 7.")
def oxides(c):
    page(c, FULL, 3.4)
    for y, t in ((8.15, "pattern"), (7.15, "lithium row"), (6.35, "sodium row"), (3.0, "oxygen atoms"), (2.5, "for 2 atoms"), (2.0, "of the element")):
        c.text((0.1, y), t, pos="right", gap=0, size="footnotesize")
    for k in range(7):
        x = 3.25 + 1.55 * k
        c.path([(x - 0.72, 7.7), (x + 0.72, 7.7), (x + 0.72, 8.55), (x - 0.72, 8.55)], closed=True, color=SEVEN[k], width=1.0, fill=tint(SEVEN[k], 0.82), layer=FILL)
        c.label((x, 8.12), f(PATTERN[k]), pos="center")
        for y, s in ((7.15, LINE[k]), (6.35, LINE[7 + k])):
            c.label((x, y), f(OXIDE[s]) if OXIDE[s] else r"\text{--}", pos="center", size="footnotesize")
        top = pile(c, x, 0.4, k + 1, r=0.33, colour="#BE123C")
        c.label((x, top), str(k + 1), pos="above", gap=2.5, size="footnotesize")
    c.segment((2.4, 5.85), (13.35, 5.85), color="light", width=0.8)
    c.segment((2.4, 0.36), (13.35, 0.36), color="ink", width=0.8)
