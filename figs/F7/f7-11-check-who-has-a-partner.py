"""F7, Chapter 11, fig:oct-check-partner. The seven f orbitals of a metal and the six combinations of the ligands."""

from _f7_11 import page, shelf, small_row

from chb.figlib import WIDE, figure


@figure("f7-11-check-who-has-a-partner", size=(WIDE, 1.7), kind="drawing",
        alt="Two columns. At the left the seven f orbitals of the metal: one of the row a2u, three t1u and three t2u. At the right the six ligands: one a1g, two eg and three t1u.")
def partners(c):
    page(c, WIDE, 1.7)
    w = {1: 0.8, 2: 1.8, 3: 2.8}
    for x, word, rows, side in ((3.4, "seven f orbitals", (("A2u", 1), ("T1u", 3), ("T2u", 3)), "left"), (7.4, "six ligands", (("A1g", 1), ("Eg", 2), ("T1u", 3)), "right")):
        for k, (r, n) in enumerate(rows):
            a = x + (1.4 if side == "left" else 0) - (w[n] if side == "left" else 0)
            shelf(c, a, 2.8 - 1.0 * k, w[n], small_row(r), many=n, side=side, size="")
        c.text((x if side == "left" else x + 1.4, 3.75), word, size="small")
