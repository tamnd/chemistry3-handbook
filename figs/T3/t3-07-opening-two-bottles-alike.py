"""T3, Chapter 7, fig:cgr-opening-two-bottles-alike. Two bottles that look alike, and a counter that tells them apart."""

from _t3 import GREY, MARK, MASS, page, says, tint, words
from _t3_07 import YOUNG, bottle

from chb.figlib import FULL, figure


@figure("t3-07-opening-two-bottles-alike", size=(FULL, 3.5), kind="drawing",
        alt="Two bottles of the same shape stand on a shelf. The left one has a label that says made from plants, the right one has "
            "no words. Behind them a counter for young carbon shows 100 of 100 atoms for the left bottle and 0 of 100 for the right "
            "one.")
def views(c):
    page(c, FULL, 3.5)
    W = 13.46
    bottle(c, 2.6, 2.0, 5.6, GREY, ["made", "from", "plants"])
    bottle(c, 6.4, 2.0, 5.6, GREY, ["", "", ""])
    c.segment((0.5, 1.95), (12.9, 1.95), width=1.6)
    words(c, 2.6, 1.45, "bottle 1")
    words(c, 6.4, 1.45, "bottle 2")
    words(c, 4.5, 0.75, "the same shape, the same mass, the same chain", colour=MASS)
    c.rounded_rect(8.9, 2.1, 12.9, 7.3, 0.2, color="ink", width=1.2, fill=tint(GREY, 0.93))
    words(c, 10.9, 6.8, "counter for")
    words(c, 10.9, 6.4, "young carbon")
    for x, n, name in ((9.95, 100, "bottle 1"), (11.85, 0, "bottle 2")):
        c.polygon([(x - 0.45, 3.35), (x + 0.45, 3.35), (x + 0.45, 5.35), (x - 0.45, 5.35)], fill="white", color="ink", width=0.8, layer=MARK)
        if n:
            c.polygon([(x - 0.45, 3.35), (x + 0.45, 3.35), (x + 0.45, 3.35 + 0.02 * n), (x - 0.45, 3.35 + 0.02 * n)], fill=tint(YOUNG, 0.5), color=YOUNG, width=0.8, layer=MARK)
        words(c, x, 5.7, f"{n}", colour=YOUNG if n else "ink")
        words(c, x, 2.95, name)
    words(c, 10.9, 2.5, "of 100 atoms", colour="mutedtext")
    says(c, 12.9, 0.75, "invented bottles")
