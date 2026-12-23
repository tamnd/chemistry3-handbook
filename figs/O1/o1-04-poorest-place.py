"""O1, Chapter 4, fig:psh-poorest. Three places that look poor, and only one that takes a pair."""

from _o1 import POOR
from _o1_04 import RIGHT, WRONG, page, put, ring, words

from chb.figlib import FULL, figure, molecules

H = 2.4


@figure("o1-04-poorest-place", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The ion of choline with rings around three places. Nitrogen has four lines and a plus sign: no room. The carbon "
            "atom beside it: room only if a whole group leaves. The hydrogen atom of the OH group: room, if oxygen keeps the "
            "pair of the bond.")
def poorest_place(c):
    page(c, FULL, H)
    mol = molecules.structure("structures/choline.yaml")
    d = put(c, lambda cc, p: molecules.lewis(cc, mol, p, bond=1.45, h=(7,)), 2.2, 3.2)
    n, cc2, o = d.atom(2), d.atom(5), d.atom(7)
    h = d.atom(len(d.places)) if hasattr(d, "places") else o + [1.2, -0.7]
    for p, r in ((n, 0.42), (cc2, 0.5), (h, 0.32)):
        ring(c, p, r, POOR, dash="dashed")
    words(c, 2.0, 0.75, "N: a plus sign,", WRONG)
    words(c, 2.0, 0.3, "but no room", WRONG)
    words(c, 6.2, 0.75, "C: room only if", "ink")
    words(c, 6.2, 0.3, "a whole group leaves", "ink")
    words(c, 10.8, 0.75, "H: room, if O keeps", RIGHT)
    words(c, 10.8, 0.3, "the pair of its line", RIGHT)
