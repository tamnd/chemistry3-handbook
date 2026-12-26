"""O3, Chapter 1: check which can fail."""

from _o3_01 import GREY, lines, molecules, page, tint, way, words

from chb.figlib import FULL, figure


@figure("o3-01-check-which-can-fail", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four cards with sentences about one reaction. 1: The mark will be in the alcohol. 2: The molecules find the best way. "
            "3: Twice as much hydroxide makes the rate twice as large. 4: The mechanism depends on the conditions.")
def check_which_can_fail(c):
    page(c, FULL, 1.75)
    say = (["The mark will be", "in the alcohol."], ["The molecules find", "the best way."], ["Twice as much hydroxide makes", "the rate twice as large."], ["The mechanism depends", "on the conditions."])
    for k, t in enumerate(say):
        x, y = 0.15 + 6.75 * (k % 2), 2.4 - 2.1 * (k // 2)
        c.rounded_rect(x, y, x + 6.5, y + 1.85, 0.12, color=GREY, width=0.9, fill=tint(GREY, 0.95))
        c.circle((x + 0.6, y + 0.92), 0.3, color=GREY, width=1.0, fill="white")
        words(c, x + 0.6, y + 0.92, str(k + 1))
        lines(c, x + 1.2, y + 0.92, t, pos="right")
