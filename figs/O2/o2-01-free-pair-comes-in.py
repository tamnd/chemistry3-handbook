"""O2, Chapter 1, fig:mov-free-pair. The three drawings of an ester and of an amide."""

from _o2 import CENTRE, page
from _o2_01 import frame, say

from chb.figlib import FULL, figure, molecules

H = 3.1
ROWS = (("an ester", "methyl-ethanoate-three-drawings", "counts a little", 5.6), ("an amide", "ethanamide-three-drawings", "counts more", 2.15))


@figure("o2-01-free-pair-comes-in", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows of three drawings with arrows with two heads between them. Upper row, methyl acetate: with C=O, then with a plus at carbon and a minus at oxygen, then with a double bond from carbon to the lower oxygen atom, which has a plus. "
            "Lower row, acetamide: the same with nitrogen. Under the last drawing stands how much it counts: a little for the ester, more for the amide.")
def pairs(c):
    page(c, FULL, H)
    for words, name, much, y in ROWS:
        m = molecules.mechanism(f"mechanisms/{name}.yaml")
        say(c, 0.05, y + 1.35, words, pos="right")
        for k, x in enumerate((1.0, 5.25, 9.5), 1):
            place, right = frame(c, m, k, x, y, pin=2, bond=0.85, shade=[(CENTRE, 2, 4)] if k == 3 else ())
            if k < 3:
                molecules.reaction_arrow(c, (x + 2.95, y + 0.2), "<->", 1.0)
            else:
                say(c, x + 2.45, y + 0.85, much, CENTRE)
