"""B3, Chapter 6, fig:trx-beginnings. Ten invented beginnings from letter -38 to letter +5; in the columns of the two boxes the letters of TTGACA and TATAAT are as common as in the shares of the source (the right box) and as chosen (the left box)."""

from _b3 import GREY, page
from _b3_01 import words
from _b3_06 import BEGINNINGS, LEFT, MACHINE, RIGHT_BOX, RNA, SIGMA, field, mono
from chb.figlib import FULL, figure


@figure("b3-06-beginnings-under-one-another", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Ten rows of 43 letters under one another. Near letter minus 35 a column of six letters is tinted, and most rows have some letters of T T G A C A there. Near letter minus 10 another one is tinted, with letters of T A T A A T. The first letter of the message stands in one column on the right and is mostly A.")
def beginnings(c):
    page(c, FULL, 2.45)
    x, p, top = 0.45, 0.3, 4.55
    low = top - 9 * 0.45
    for a, ink in ((3, SIGMA), (26, MACHINE)):
        field(c, x + (a - 0.5) * p, x + (a + 5.5) * p, (top + low) / 2, ink, top - low + 0.45, 0.88)
    field(c, x + 37.5 * p, x + 42.5 * p, (top + low) / 2, RNA, top - low + 0.45, 0.92)
    for j, row in enumerate(BEGINNINGS):
        inks = {3 + k: SIGMA for k in range(6) if row[3 + k] == LEFT[k]} | {26 + k: MACHINE for k in range(6) if row[26 + k] == RIGHT_BOX[k]}
        inks[38] = RNA
        mono(c, x, top - 0.45 * j, row, p, inks, "footnotesize")
    mono(c, x + 3 * p, 5.15, LEFT, p, dict.fromkeys(range(6), SIGMA))
    mono(c, x + 26 * p, 5.15, RIGHT_BOX, p, dict.fromkeys(range(6), MACHINE))
    for n, k in ((-35, 3), (-10, 28), (1, 38)):
        words(c, x + k * p, 5.75, f"{n:+d}".replace("-", "−"), colour=GREY)
    c.arrow((x + 38 * p, 5.2), (x + 42.5 * p, 5.2), color=RNA, width=1.6)
