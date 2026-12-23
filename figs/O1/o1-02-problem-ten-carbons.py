"""O1, Chapter 2, fig:drw-ten-carbons. A problem: the ten carbon atoms of menthol, to sort by their neighbours."""

from _o1_02 import beside, dots, page, record, skeleton
from chb.figlib import FULL, figure

H = 2.1
MOL = record("menthol")
NEAR = {n: sum(MOL.atoms[b.b if b.a == n - 1 else b.a].symbol == "C" for b in MOL.bonds if n - 1 in (b.a, b.b)) for n in range(1, 12) if MOL.atoms[n - 1].symbol == "C"}


@figure("o1-02-problem-ten-carbons", size=(FULL, H), aspect="auto", kind="structure",
        alt="The skeleton of menthol, a ring of six carbon atoms with CH3, OH and a branch of three carbon atoms. A dot and a letter from a to j "
            "mark the ten carbon atoms.")
def problem_ten(c):
    page(c, FULL, H)
    assert sorted(NEAR.values()) == [1, 1, 1, 2, 2, 2, 2, 3, 3, 3]
    d = skeleton(c, MOL, (6.7, 2.7), bond=1.15)
    dots(c, d, NEAR, "#0F6868", 0.12)
    for letter, n in zip("abcdefghij", NEAR, strict=True):
        c.text(d.atom(n) + 0.36 * beside(d, n), letter, color="#0F6868")
