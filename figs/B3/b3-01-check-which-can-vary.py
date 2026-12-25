"""B3, Chapter 1, fig:tfp-check-vary. Three plans of a chain: one unit again and again, a group of four again and again, and a free order."""

from _b3 import EDGE, page, tint
from _b3_01 import words
from _b3_strand import FILL, SIGN
from chb.figlib import FULL, figure

PLANS = (("A", "one unit, again and again", "AAAAAAAAAAAA"), ("B", "one group of four, again and again", "ACGTACGTACGT"), ("C", "a free order", "GATTACAGCTCA"))


@figure("b3-01-check-which-can-vary", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Three chains of twelve units. Chain A has the unit A twelve times. Chain B has the group A, C, G, T three times. Chain C has the order G, A, T, T, A, C, A, G, C, T, C, A.")
def check_which_can_vary(c):
    page(c, FULL, 2.05)
    for j, (name, plan, letters) in enumerate(PLANS):
        y = 4.4 - 1.65 * j
        words(c, 0.4, y - 0.15, name)
        words(c, 1.0, y + 0.5, plan, "right", "mutedtext")
        for k, a in enumerate(letters):
            x = 1.0 + 1.0 * k + (0.18 * (k // 4 - 1) if name == "B" else 0)
            if k < 11:
                c.segment((x + 0.7, y - 0.15), (x + 1.05, y - 0.15), color=EDGE, width=1.2)
            c.rounded_rect(x, y - 0.47, x + 0.75, y + 0.17, 0.08, fill=tint(FILL[a], 0.0), color=EDGE, width=0.7)
            words(c, x + 0.375, y - 0.15, a, colour=SIGN[a])
