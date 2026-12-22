"""F4, Chapter 6, fig:dep-quarter. The cross of L-alanine after a half turn and after a quarter turn of the paper."""

from _f4_06 import ALANINE, BAD, GOOD, L_ALANINE, cross, page, sign

from chb.figlib import FULL, figure

UP, DOWN, LEFT, RIGHT = (0, 1, -0.6), (0, -1, -0.6), (-1, 0, 0.6), (1, 0, 0.6)


def shows(top, right, bottom, left):
    """L or D: the hand that a cross with these four groups means."""
    return "L" if sign(ALANINE, {top: UP, right: RIGHT, bottom: DOWN, left: LEFT}) == L_ALANINE else "D"


@figure("f4-06-quarter-turn-changes-hand", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Three crosses. In the middle L-alanine with COOH above and NH2 at the left. At the left the same after a half turn: "
            "CH3 above and NH2 at the right, still L-alanine. At the right after a quarter turn: NH2 above and COOH at the "
            "right, which now means D-alanine.")
def quarter_turn_changes_hand(c):
    page(c, FULL, 1.95, low=0.0)
    y = 3.1
    for x, four, words, want in ((2.2, ("CH3", "NH2", "COOH", "H"), "after a half turn", "L"),
                                 (6.75, ("COOH", "H", "CH3", "NH2"), "the cross", "L"),
                                 (11.3, ("NH2", "COOH", "H", "CH3"), "after a quarter turn", "D")):
        assert shows(*four) == want
        top, right, bottom, left = four
        cross(c, (x, y), [(left, right)], top, bottom, arm=0.95, end=1.0)
        c.text((x, 1.05), words, color="mutedtext")
        c.text((x, 0.45), f"{want}-alanine", color=GOOD if want == "L" else BAD)
    c.arrow((5.0, y), (4.2, y), color="muted")
    c.arrow((8.4, y), (9.2, y), color="muted")
