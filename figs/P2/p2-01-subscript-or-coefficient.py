"""P2, Chapter 1, fig:eqp-subscript-or-coefficient. Two ways to make the oxygen fit: count two molecules, or change one."""

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

ALT = ("Two rows. First row: two hydrogen molecules and one oxygen molecule give two water molecules. Second row: one "
       "hydrogen molecule and one oxygen molecule give one molecule of hydrogen peroxide, in which the two oxygen "
       "atoms are bonded to each other. Both rows are balanced.")

R, O = 0.34, 0.78
PEROXIDE = {"H2O2": [("O", 0, 0), ("O", O, 0), ("H", -0.32, 0.6), ("H", O + 0.32, -0.6)]}
ROWS = [({"H2": 2, "O2": 1}, {"H2O": 2}, "water"),
        ({"H2": 1, "O2": 1}, {"H2O2": 1}, "hydrogen peroxide")]


@figure("p2-01-subscript-or-coefficient", size=(FULL, 2.2), alt=ALT, kind="particles")
def subscript_or_coefficient(c):
    for (left, right, words), y in zip(ROWS, (3.1, 0), strict=True):
        ch.conserved(left, right)
        c.rounded_rect(7.9, y - 0.75, 16.6, y + 1.55, 0.15, color=None, fill=tint("ink", 0.94))
        n = left["H2"]
        for i in range(n):
            ch.molecule(c, (1.3, y + 0.45 * (2 * i - n + 1)), "H2", r=R)
        c.label((1.3, y + 1.15), ch.terms({"H2": n}))
        c.label((3.0, y), "+")
        ch.molecule(c, (4.6, y), "O2", r=R)
        c.label((4.6, y + 1.15), ch.terms({"O2": 1}))
        c.arrow((6.0, y), (7.5, y), width=1.2)
        (s, k), = right.items()
        for i in range(k):
            ch.molecule(c, (9.4 + 0.85 * (2 * i - k + 1), y), s, r=R, shapes=PEROXIDE)
        c.label((9.4, y + 1.15), ch.terms(right))
        c.text((11.6, y), words, pos="right", gap=0)
