"""B3, Chapter 10, fig:swi-bag. The bag of 29 slips "any place" and 10 slips "the place", and one round in which the first good slip comes with the fourth draw."""

from _b3 import page
from _b3_01 import words
from _b3_10 import BRAKE, GREY, tint
from chb.figlib import FULL, figure


def slip(c, x, y, good, w=1.7, h=0.62):
    ink = BRAKE if good else GREY
    c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], fill=tint(ink, 0.7 if good else 0.93), color=ink, width=1.0)
    words(c, x, y, "the place" if good else "any place")


@figure("b3-10-bag-of-slips", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="On the left a bag with 29 slips any place and 10 slips the place. On the right four slips in a row, the first three with any place and the fourth with the place. Under them the number 4 is written down.")
def bag(c):
    page(c, FULL, 2.4)
    c.path([(1.1, 5.0), (0.55, 3.9), (0.35, 2.2), (0.7, 1.05), (3.3, 1.05), (3.65, 2.2), (3.45, 3.9), (2.9, 5.0)], color="#78350F", width=1.6, fill="#FBF3E4", smooth=True)
    c.path([(1.05, 4.75), (2.0, 4.62), (2.95, 4.75)], color="#78350F", width=1.4)
    slip(c, 2.0, 3.55, False)
    words(c, 2.0, 2.95, "29 times")
    slip(c, 2.0, 2.2, True)
    words(c, 2.0, 1.6, "10 times")
    words(c, 9.0, 5.2, "one round")
    for k in range(4):
        x = 5.4 + 2.2 * k
        slip(c, x, 3.75, k == 3)
        words(c, x, 4.4, f"draw {k + 1}", colour="mutedtext")
        if k < 3:
            c.arrow((x + 0.88, 3.75), (x + 1.32, 3.75), color=GREY, width=0.8)
    words(c, 4.55, 2.35, "Write down: 4", "right", BRAKE)
    words(c, 4.55, 1.7, "taken with ten repressors, free with one or three", "right")
    words(c, 4.55, 1.05, "Each slip goes back into the bag.", "right", "mutedtext")
