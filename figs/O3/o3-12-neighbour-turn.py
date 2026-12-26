"""O3, Chapter 12: neighbour turn."""

from _o3_12 import CIS, RING_BONDS, TRANS
from _o3_12_draw import FULL, page, ACID, balls, words, figure


@figure("o3-12-neighbour-turn", size=(FULL, 2.7), aspect="auto", kind="molecule-3d",
        alt="Two ball and stick models of a ring of six with a bromine atom and an ethanoate group. A dashed line goes from "
            "the free oxygen atom of the group to the carbon atom that holds bromine. Left, the oxygen atom comes from "
            "behind, 152 degrees away from bromine. Right, it comes from the side, 96 degrees away.")
def neighbour_turn(c):
    page(c, FULL, 2.7)
    for atoms, x, title, turn, tilt, deg in ((TRANS, 4.1, "opposite sides", 0, 0, 152), (CIS, 9.5, "the same side", 0, 0, 96)):
        balls(c, atoms, RING_BONDS, turn, tilt, 0.62, (x, 3.75 if atoms is TRANS else 3.1), dashes=((2, 9),))
        words(c, x + 0.3, 6.35, title)
        words(c, x + 0.3, 0.35, f"O to C to Br: {deg}°", ACID)
