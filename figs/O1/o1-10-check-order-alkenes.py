"""O1, Chapter 10, fig:alk-check-order. Five alkenes C6H12, not in order."""

from _o1_10 import mid, mol, page, words

from chb.figlib import FULL, figure

H = 1.75
FIVE = [("2-methylpent-1-ene", "2-methylpent-1-ene", 2.3, 3.1), ("2-3-dimethylbut-2-ene", "2,3-dimethylbut-2-ene", 6.75, 3.1),
        ("hex-1-ene", "hex-1-ene", 11.2, 3.1), ("2-methylpent-2-ene", "2-methylpent-2-ene", 4.3, 1.05), ("3e-hex-3-ene", r"(\textit{E})-hex-3-ene", 9.2, 1.05)]


@figure("o1-10-check-order-alkenes", size=(FULL, H), kind="drawing",
        alt="Five skeletal formulas: 2-methylpent-1-ene, 2,3-dimethylbut-2-ene, hex-1-ene, 2-methylpent-2-ene and (E)-hex-3-ene.")
def order(c):
    page(c, FULL, H)
    for record, show, x, y in FIVE:
        assert mol(record).counts == {"C": 6, "H": 12}
        mid(c, record, x, y + 0.25, bond=0.62)
        words(c, x, y - 0.75, show)
