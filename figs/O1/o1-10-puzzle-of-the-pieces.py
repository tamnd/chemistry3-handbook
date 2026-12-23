"""O1, Chapter 10, fig:alk-puzzle. Four pieces with C=O, and one alkene that is built from two of them: the still picture."""

from _o1_10 import GREY, LOW, mid, mol, page, words

from chb.figlib import FULL, figure

H = 2.7
PIECES = [("formaldehyde", "methanal"), ("ethanal", "ethanal"), ("propanal", "propanal"), ("acetone", "propan-2-one")]


@figure("o1-10-puzzle-of-the-pieces", size=(FULL, H), kind="drawing",
        alt="Four cards: methanal, ethanal, propanal and propan-2-one, each with a double bond to oxygen. Two of them, ethanal and propan-2-one, have a blue frame, and lines from them lead to a "
            "field with 2-methylbut-2-ene.")
def puzzle(c):
    page(c, FULL, H)
    a, b, d = (mol(k).counts for k in ("2-methylbut-2-ene", "acetone", "ethanal"))
    assert all(a[s] == b[s] + d[s] for s in ("C", "H"))
    w = 13.46 / 4
    for k, (record, name) in enumerate(PIECES):
        x, lit = w * (k + 0.5), record in ("ethanal", "acetone")
        c.rounded_rect(x - w / 2 + 0.12, 3.75, x + w / 2 - 0.12, 6.7, 0.12, color=LOW if lit else GREY, width=1.6 if lit else 0.7)
        mid(c, record, x, 5.45, bond=0.8)
        words(c, x, 4.1, name)
        if lit:
            c.path([(x, 3.65), (x + (6.73 - x) * 0.55, 2.55)], color=LOW, width=0.9, arrow="->")
    words(c, 3.6, 1.55, "take both O away,", GREY)
    words(c, 3.6, 1.13, "join the ends", GREY)
    mid(c, "2-methylbut-2-ene", 6.9, 1.6, bond=0.85)
    words(c, 6.9, 0.35, "2-methylbut-2-ene")
