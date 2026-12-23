"""O1, Chapter 2, fig:drw-order. A check question: four chains of 18 carbon atoms without their names."""

from _o1_02 import groups, moved, page, record, skeleton
from chb.figlib import FULL, figure

H = 2.95
FOUR = (("A", "linoleic-acid", -30, 2.95, 5.4, 2), ("B", "stearic-acid", 0, 5.4, 0.65, 0), ("C", "elaidic-acid", 0, 7.4, 2.6, 1), ("D", "oleic-acid", 30, 9.6, 5.5, 1))


@figure("o1-02-check-order-of-melting", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four acids with 18 carbon atoms. A has two cis double bonds and two bends. B is a straight zigzag. C has one double bond and is "
            "straight. D has one double bond and one bend.")
def check_order(c):
    page(c, FULL, H)
    for letter, file, turn, x, y, doubles in FOUR:
        mol = moved(record(file), turn)
        assert sum(k == "double" for k, _ in groups(mol)) == doubles
        b = skeleton(c, mol, (x, y), bond=0.48).box
        c.text((b[0] - 0.25, (b[1] + b[3]) / 2 if letter in "BC" else b[3]), rf"\textbf{{{letter}}}", color="accent")
