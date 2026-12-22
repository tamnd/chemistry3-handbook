"""F4, Chapter 6, fig:dep-problem-moves. A cross in a frame and six others with the same groups."""

from _f4_06 import LACTIC, MOVES, START, cross, cross_hand, page

from chb.figlib import FULL, figure


@figure("f4-06-problem-fischer-moves", size=(FULL, 3.2), aspect="auto", kind="structure",
        alt="Seven crosses with COOH, H, OH and CH3. The first, in a frame, has COOH above, H at the right, CH3 below and OH at "
            "the left. The others, A to F, have the same groups in other places.")
def problem_fischer_moves(c):
    assert [cross_hand(m) == cross_hand(START) for m in MOVES] == [True, False, True, False, True, False]
    assert len(LACTIC) == 4
    page(c, FULL, 3.2, low=0.0)
    c.rounded_rect(0.5, 2.3, 3.5, 6.3, 0.1, color="accent", width=1.0)
    for k, four in enumerate((START, *MOVES)):
        top, right, bottom, left = four
        x, y = (2.0, 4.5) if not k else (5.9 + 3.05 * ((k - 1) % 3), 6.35 - 4.0 * ((k - 1) // 3))
        cross(c, (x, y), [(left, right)], top, bottom, arm=0.65, end=1.05)
        c.text((x, 2.7) if not k else (x - 0.9, y + 1.05), "the start" if not k else "ABCDEF"[k - 1])
