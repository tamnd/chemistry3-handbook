"""B3, Chapter 7, fig:rnp-hen-egg. DNA and protein that need each other, and RNA that stores and acts."""

from _b3 import DNA, GREY, PROTEIN, RNA, page
from _b3_01 import lines, panel, words
from _b3_ideas import box, link
from chb.figlib import FULL, figure


@figure("b3-07-hen-and-egg", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="On the left a box with DNA and a box with protein and an arrow each way: DNA holds the text for protein, and protein copies DNA. On the right one box with RNA and two arrows to the words stores a text and acts.")
def hen_and_egg(c):
    page(c, FULL, 2.5)
    for k, title in enumerate(("now: each needs the other", "perhaps once: one for both")):
        x0 = 0.06 + 6.74 * k
        panel(c, x0, 0.15, x0 + 6.6, 6.2, GREY, 0.97)
        words(c, x0 + 3.3, 5.8, title)
    a, b = box(c, 1.45, 3.1, 1.9, 1.0, "DNA", DNA, True), box(c, 5.25, 3.1, 1.9, 1.0, "protein", PROTEIN, True)
    link(c, a, b, shift=0.25)
    link(c, b, a, shift=0.25)
    lines(c, 3.35, 4.65, ("holds the text",))
    lines(c, 3.35, 1.75, ("copies the text", "and does the work"))
    r = box(c, 8.2, 3.1, 1.9, 1.0, "RNA", RNA, True)
    s, t = box(c, 11.7, 4.2, 2.6, 0.9, "holds a text", GREY), box(c, 11.7, 2.0, 2.6, 0.9, "does work", GREY)
    link(c, r, s)
    link(c, r, t)
    words(c, 10.0, 0.75, "both of them badly", colour="mutedtext")
