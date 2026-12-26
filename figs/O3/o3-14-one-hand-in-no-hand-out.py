"""O3, Chapter 14: one hand in no hand out."""

from _o3_14 import places
from _o3_14_draw import FULL, page, cage, CENTRE, EXO, IN, OUT, TURN, words, figure


@figure("o3-14-one-hand-in-no-hand-out", size=(FULL, 2.7), aspect="auto", kind="structure",
        alt="At the left the exo ester with the group X on C2, and a mark on C2. An arrow goes to two products. In the first "
            "the guest Y sits on the marked carbon atom. The second is the mirror image of the first: Y sits on the old C1, "
            "and the marked carbon atom is now a head of the cage.")
def one_hand_in_no_hand_out(c):
    page(c, FULL, 2.7)
    P = places("norbornane")
    M = [(e, -x, y, z) for e, x, y, z in P]
    low = {1: (0.03, -0.32)}
    cage(c, P, (1.7, 3.9), 0.74, guests=[(1, EXO, "X", OUT)], spots=[(1, CENTRE)], nudge=low)
    c.arrow((4.1, 3.9), (4.9, 3.9), color="ink", width=1.0)
    cage(c, P, (6.4, 3.9), 0.74, guests=[(1, EXO, "Y", IN)], spots=[(1, CENTRE)], nudge=low)
    words(c, 9.05, 3.9, "+")
    cage(c, M, (11.85, 3.9), 0.74, turn=-TURN, guests=[(1, EXO, "Y", IN)], spots=[(0, CENTRE)], names="2174563", nudge=low)
    words(c, 1.9, 1.35, "one hand")
    words(c, 6.6, 1.35, "one half: Y on C2")
    words(c, 11.6, 1.35, "one half: Y on C1")
    c.circle((3.6, 0.45), 0.11, fill=CENTRE, color=CENTRE, width=0.5)
    words(c, 3.85, 0.45, "the carbon atom that carried X; each atom keeps its number", "mutedtext", "right")
