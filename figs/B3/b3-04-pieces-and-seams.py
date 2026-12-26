"""B3, Chapter 4, fig:rpl-pieces. From pieces to one strand in three steps: the second polymerase takes the RNA of the older piece out and fills in DNA, one bond is left open, and DNA ligase closes it."""

from _b3 import RNA, WRONG, page, tint
from _b3_01 import words
from _b3_04 import HOLD, NEW, OLD, bar, grow, teeth
from _b3_strand import end
from chb.figlib import FULL, figure


@figure("b3-04-pieces-and-seams", size=(FULL, 2.85), aspect="auto", kind="mechanism",
        alt="Four rows with a dark template and two new pieces. First the older piece on the left begins with a purple primer. Then a polymerase comes from the right, cuts the primer out and fills in DNA. Then only a small gap marks one missing bond. In the last row the strand is whole.")
def pieces_and_seams(c):
    page(c, FULL, 2.85)
    left, right, seam = 4.0, 13.0, 8.0
    rows = ("two pieces", "RNA out, DNA in", "one bond is missing", "the seam is closed")
    for j, t in enumerate(rows):
        y = 5.8 - 1.8 * j
        words(c, 0.15, y + 0.25, f"{j + 1}. {t}", "right")
        meet = (seam + 0.0, seam - 0.95, seam - 1.4, seam - 1.4)[j]
        if j == 1:
            c.rounded_rect(meet - 0.35, y - 0.22, meet + 1.0, y + 0.8, 0.3, fill=tint(HOLD, 0.72), color=HOLD, width=1.0)
            words(c, meet + 0.4, y + 1.05, "second polymerase", colour=HOLD)
        teeth(c, left, right, y + 0.05, y + 0.5)
        bar(c, left, right, y, OLD, 0.15)
        v = y + 0.52
        if j == 3:
            grow(c, right, left, v)
        else:
            grow(c, right, meet + 0.07, v)
            older = seam - 1.4
            if j < 2:
                bar(c, older, (seam - 0.07, meet - 0.07)[j], v, RNA)
            grow(c, older - (0.0 if j < 2 else 0.07), left, v)
        if j == 0:
            end(c, right, v, "5", "right")
            end(c, left, v, "3", "left")
            end(c, left, y, "5", "left")
            end(c, right, y, "3", "right")
            words(c, seam - 0.75, y + 1.0, "primer", colour=RNA)
        if j == 2:
            c.circle((meet, v), 0.28, color=WRONG, width=1.6)
            words(c, meet + 0.45, y + 1.0, "3′ OH beside 5′ phosphate".replace("′", r"\textquotesingle{}"), "right", WRONG)
        if j == 3:
            c.circle((meet, v), 0.28, color=HOLD, width=1.6)
            words(c, meet + 0.45, y + 1.0, "DNA ligase", "right", HOLD)
