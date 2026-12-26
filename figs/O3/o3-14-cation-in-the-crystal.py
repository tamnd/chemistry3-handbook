"""O3, Chapter 14: cation in the crystal."""

from _o3_14 import facing
from _o3_14_draw import FULL, page, cage, model, OPEN, words, figure


@figure("o3-14-cation-in-the-crystal", size=(FULL, 2.9), aspect="auto", kind="crystal",
        alt="The computed cage of the ion from two sides. Left, seen from the front, the atom C6 stands over the middle of "
            "the bond from C1 to C2, with a dotted line to each of them. Right, seen along the bond from C1 to C2, a dashed "
            "line marks the mirror plane through C6, C5 and C4.")
def cation_in_the_crystal(c):
    page(c, FULL, 2.9)
    p = facing("bridged")
    q = cage(c, p, (3.4, 4.0), 1.35, -8, -32, OPEN, ((0, 5), (1, 5)), nudge={4: (0.27, 0.12), 5: (0, 0.27), 6: (0.3, 0.1)}, width=2.2)
    words(c, 3.4, 0.8, "from the front: C6 between C1 and C2")
    words(c, 3.4, 0.3, "C6 stands equally far from both", "mutedtext")
    q = cage(c, p, (10.0, 4.0), 1.35, 90, 0, OPEN, ((0, 5), (1, 5)), names=" " * 7, width=2.2)
    for i, t, d in ((0, "1, 2", (0.0, -0.32)), (2, "3, 7", (-0.45, 0.0)), (3, "4", (0.0, 0.3)), (4, "5", (0.3, 0.1)), (5, "6", (0.3, 0.0))):
        words(c, q[i][0] + d[0], q[i][1] + d[1], t, "mutedtext")
    words(c, 10.0, 0.8, "from the side: C1 hides C2, C7 hides C3")
    words(c, 10.0, 0.3, "4, 5 and 6 lie in the plane of the page", "mutedtext")
    model(c, 13.3, 7.05)
