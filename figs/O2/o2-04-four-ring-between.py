"""O2, Chapter 4, fig:gri-four-ring. An ylide and ethanal, the ring of four, and propene with the oxide."""

from _o2 import move, page, state
from _o2_04 import go, new, phenyls, say

from chb.figlib import FULL, figure, molecules

H = 2.0


@figure("o2-04-four-ring-between", size=(FULL, H), kind="mechanism",
        alt="Three drawings with Ph for each ring on phosphorus. First the ylide and ethanal: the pair on carbon goes to C=O, and the pair of C=O goes to phosphorus. Then a ring of four atoms, carbon, "
            "carbon, oxygen and phosphorus, with two arrows that open it. Last propene and triphenylphosphine oxide.")
def ring(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/ylide-and-ethanal.yaml")
    x, y = 0.55, 2.75
    for k, letter in ((1, "A"), (2, "L*"), (3, "")):
        d, at = state(c, m, k, x, y, bond=0.9, letters=(1,) if k == 1 else ())
        index = m.states[k - 1].index
        phenyls(c, d, [index[n] + 1 for n in (3, 4, 8)])
        if k == 2:
            new(c, d, index[1] + 1, index[5] + 1)
            new(c, d, index[2] + 1, index[6] + 1)
        x = d.box[2] + 0.35
        if letter:
            go(c, x, y, 1.15)
            move(c, letter, x + 0.5, y + 0.42)
            x += 1.85
    for x, words in ((1.9, "ylide and ethanal"), (6.9, "ring of four"), (11.4, "alkene and oxide")):
        say(c, x, 0.35, words, "mutedtext")
