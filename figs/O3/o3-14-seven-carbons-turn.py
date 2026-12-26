"""O3, Chapter 14: seven carbons turn."""

from _o3_14 import places
from _o3_14_draw import FULL, page, cage, words, figure


@figure("o3-14-seven-carbons-turn", size=(FULL, 2.35), aspect="auto", kind="molecule-3d",
        alt="Norbornane, a cage of seven carbon atoms with numbers, from the front and from above. From the front C7 is the "
            "top of the cage. From above C7 is in the middle, with C1 below it and C4 above it on the page, C2 and C3 at the "
            "right and C5 and C6 at the left.")
def seven_carbons_turn(c):
    page(c, FULL, 2.35)
    P = places("norbornane")
    cage(c, P, (3.2, 3.45), 1.15, nudge={1: (0.03, -0.32)})
    cage(c, P, (10.0, 3.35), 1.15, 0, 78, nudge={7: (0.28, 0.0), 1: (0, -0.3), 4: (0, 0.3)})
    words(c, 3.2, 0.4, "from the front")
    words(c, 10.0, 0.4, "from above")
