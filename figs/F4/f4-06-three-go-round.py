"""F4, Chapter 6, fig:dep-three-round. One group of the cross stays, the other three go round: the hand stays."""

from _f4_06 import cross, page
from _f4_06 import ALANINE, L_ALANINE, sign

from chb.figlib import FULL, figure

UP, DOWN, LEFT, RIGHT = (0, 1, -0.6), (0, -1, -0.6), (-1, 0, 0.6), (1, 0, 0.6)


@figure("f4-06-three-go-round", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Three crosses of L-alanine with COOH above. The other three groups move round by one place each time: H, CH3 and NH2 "
            "at the right, below and at the left; then NH2, H and CH3; then CH3, NH2 and H.")
def three_go_round(c):
    page(c, FULL, 1.6, low=0.0)
    y, three = 2.2, ["H", "CH3", "NH2"]
    for k in range(3):
        right, bottom, left = three[-k:] + three[:-k] if k else three
        assert sign(ALANINE, {"COOH": UP, right: RIGHT, bottom: DOWN, left: LEFT}) == L_ALANINE
        x = 2.2 + 4.55 * k
        cross(c, (x, y), [(left, right)], "COOH", bottom, arm=0.95, end=1.0, stress=())
        if k < 2:
            c.arrow((x + 1.9, y), (x + 2.65, y), color="muted")
    c.text((6.75, 0.3), "COOH stays, the three others move on by one place", color="mutedtext")
