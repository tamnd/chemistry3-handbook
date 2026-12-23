"""A2, Chapter 12, fig:hnd-problem-linalool. (R)-Linalool with a ring round its centre."""

from _a2_12 import FULL, draw, figure, letter, page, record, star


@figure("a2-12-problem-linalool-hands", size=(0.8 * FULL, 1.75), aspect="auto", kind="structure",
        alt="The skeletal formula of R linalool: a double bond at one end, then the centre with an OH group and a CH3 group, two CH2 groups, and a double bond with two CH3 groups at "
            "the other end. The centre has a red ring.")
def linalool(c):
    page(c, 0.8 * FULL, 1.75)
    mol = record("linalool-r")
    assert letter(mol, 3) == "R"
    d = draw(c, mol, 5.4, 2.25, 1.35)
    star(c, d.atom(3), 0.32, width=2.0)
