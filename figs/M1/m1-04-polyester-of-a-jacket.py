"""M1, Chapter 4, fig:stg-polyester-of-a-jacket. The repeat unit of PET and its two monomers."""

from _m1_04 import ONE, TWO, brackets, page, piece, shape, words

from chb.figlib import FULL, figure
from chb.figlib.molecules import reaction_arrow


@figure("m1-04-polyester-of-a-jacket", size=(FULL, 3.5), kind="structure",
        alt="Top: terephthalic acid, a benzene ring with two acid groups on opposite sides, and ethane-1,2-diol, two carbon atoms with an OH group each. Bottom: the repeat unit of PET between two brackets: a C=O, "
            "the ring, a second C=O, an oxygen atom, two CH2 groups and an oxygen atom. A brace marks the unit from the acid, another one the unit from the diol.")
def pet(c):
    page(c, FULL, 3.5)
    shape(c, "terephthalic-acid", 3.2, 6.75, bond=0.62)
    words(c, 6.2, 6.75, "+")
    shape(c, "ethane-1-2-diol", 9.0, 6.75, bond=0.62)
    words(c, 3.2, 8.5, "terephthalic acid")
    words(c, 9.0, 8.5, "ethane-1,2-diol")
    reaction_arrow(c, (1.4, 2.75), length=1.1)
    d, at = piece(c, ["CO", "P", "CO", "O", "C", "C", "O"], 3.0, 2.75, bond=0.74)
    x0, y0, x1, y1 = d.box
    brackets(c, x0 + 0.35, y0 - 0.12, x1 - 0.35, y1 + 0.12)
    a, b = at(0)[0] - 0.2, at(2)[0] + 0.2
    p, q = at(3)[0] - 0.2, at(6)[0] + 0.2
    c.brace((b, y0 - 0.3), (a, y0 - 0.3), color=ONE)
    c.brace((q, y0 - 0.3), (p, y0 - 0.3), color=TWO)
    words(c, (a + b) / 2, y0 - 0.95, "from the acid", ONE)
    words(c, (p + q) / 2, y0 - 0.95, "from the diol", TWO)
