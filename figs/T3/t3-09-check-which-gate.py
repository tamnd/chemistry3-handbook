"""T3, Chapter 9, fig:dlt-check-which-gate. Four claims about a milder molecule, with the three gates to mark beside each."""

from _t3 import GREY, page, words
from chb.figlib import figure


@figure("t3-09-check-which-gate", size=(5.3, 2.7), kind="drawing",
        alt="A small table. Four rows, one short claim each: does not reach the air; too large to cross a wall; no part that fits; "
            "breaks down after use. Three columns at the right, headed reach, uptake and act, each an empty box for the reader to "
            "tick which gate the claim closes.")
def check(c):
    page(c, 5.3, 2.7)
    claims = ["heavy and oily, so it does not reach the air",
              "too large to cross skin or gut",
              "no part left that fits a target inside",
              "breaks to harmless pieces after its use"]
    cols = ["reach", "uptake", "act"]
    x0, pitch, half = 7.3, 1.95, 0.35
    for j, t in enumerate(cols):
        words(c, x0 + j * pitch, 6.6, t, size="small")
    for i, claim in enumerate(claims):
        y = 5.7 - 1.3 * i
        words(c, 0.4, y, claim, pos="right")
        for j in range(3):
            cx = x0 + j * pitch
            c.rounded_rect(cx - half, y - half, cx + half, y + half, 0.08, color=GREY, width=0.9)
