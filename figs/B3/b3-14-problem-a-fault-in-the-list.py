"""B3, Chapter 14, fig:cpr-problem-fault. A list in which one repeat has changed by accident; letters invented."""

from _b3 import page, tint
from _b3_01 import words
from _b3_14 import BLOCK, INKS, field, row
from chb.figlib import FULL, figure

REPEATS = ("CTAAGC", "CTAAGC", "CGGAGC", "CTAAGC")


@figure("b3-14-problem-a-fault-in-the-list", size=(FULL, 1.0), aspect="auto", kind="drawing",
        alt="A list of four repeats with three pieces between them. Three repeats are CTAAGC. The third one, behind piece 2, is CGGAGC.")
def fault(c):
    page(c, FULL, 1.0)
    x, p, piece, y = 0.35, 0.33, 1.6, 1.45
    for k, text in enumerate(REPEATS):
        row(c, x, y, text, p, 0.55, fills=dict.fromkeys(range(6), tint(BLOCK, 0.6)), line="#374151", width=0.7)
        words(c, x + 3 * p, y - 0.33, f"repeat {k + 1}", "below", gap=1)
        x += 6 * p
        if k < 3:
            field(c, x, x + piece, y, 0.55, tint(INKS[k], 0.6), INKS[k])
            words(c, x + piece / 2, y, f"piece {k + 1}")
            x += piece
