"""B3, Chapter 7, fig:rnp-check-books. Exon 1 of 20 letters, intron of 30, exon 2 of 10. The 29 of the lariat is wrong on purpose: with the branch it is 30."""

from _b3 import GREY, page
from _b3_01 import panel, words
from _b3_07 import EDGE, INKS, INTRON, box
from _b3 import tint
from chb.figlib import FULL, figure

E1, E2 = INKS["exon 1"], INKS["exon 2"]


def bar(c, x, y, w, ink, name):
    box(c, x, y - 0.24, x + w, y + 0.24, tint(ink, 0.75), ink)
    words(c, x + w / 2, y, name)


@figure("b3-07-check-close-the-books", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Three rows. Before: one chain with 20, 30 and 10 letters, and 59 phosphates. After step 1: a piece of 20 letters with 19, and a noose of 30 letters with 10 letters behind it, with 40. After step 2: a message of 30 letters with 29, and a noose of 30 letters with 29.")
def check_close_the_books(c):
    page(c, FULL, 3.3)
    words(c, 13.2, 7.95, "phosphates that hold two sugars", "left", "mutedtext")
    for k, title in enumerate(("before", "after step 1", "after step 2")):
        y = 5.15 - 2.5 * k
        panel(c, 0.06, y, 13.4, y + 2.35, GREY, 0.98)
        words(c, 0.3, y + 1.95, title, "right")
    y = 6.0
    bar(c, 0.5, y, 2.4, E1, "20")
    bar(c, 2.9, y, 3.6, INTRON, "30")
    bar(c, 6.5, y, 1.2, E2, "10")
    words(c, 11.9, y, "59")
    y = 3.35
    bar(c, 0.5, y, 2.4, E1, "20")
    noose(c, 4.0, y)
    bar(c, 7.6, y, 1.2, E2, "10")
    words(c, 11.9, y, "19 and 40")
    y = 0.85
    bar(c, 0.5, y, 2.4, E1, "20")
    bar(c, 2.9, y, 1.2, E2, "10")
    noose(c, 5.2, y)
    words(c, 11.9, y, "29 and 29")


def noose(c, x, y):
    """The intron with its branch: a ring and a tail."""
    import math
    m, r = (x + 1.0, y + 0.45), 0.72
    c.path([(m[0] + r * math.cos(2 * math.pi * k / 40), m[1] + r * math.sin(2 * math.pi * k / 40)) for k in range(41)], color=EDGE, width=0.1)
    c.circle(m, r, fill="white", color=INTRON, width=4.0)
    a = (m[0] + 0.8 * r, m[1] - 0.6 * r)
    c.segment(a, (x + 3.6, y), color=INTRON, width=4.0)
    c.circle(a, 0.2, fill="#BE123C", color="white", width=0.8)
    words(c, *m, "30")
