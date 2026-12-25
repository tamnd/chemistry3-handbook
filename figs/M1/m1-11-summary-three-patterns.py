"""M1, Chapter 11, fig:tac-summary-patterns. The three patterns: the drawing, the letters, whether the chains crystallize, and an example."""

from _m1_11 import GREY, comb, letters, lines, page, words
from chb.figlib import FULL, figure


@figure("m1-11-summary-three-patterns", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Three rows. Isotactic: all groups on one side, only m, crystals. Syndiotactic: in turn, only r, crystals. Atactic: no order, m and r, no crystals.")
def summary_three_patterns(c):
    page(c, FULL, 3.0)
    for x, name in ((0.2, "the pattern"), (5.4, "its letters"), (7.4, "crystals?"), (10.6, "polypropylene")):
        words(c, x, 7.1, name, pos="right", colour=GREY)
    c.segment((0.2, 6.7), (13.3, 6.7), color=GREY, width=1.0)
    for y, name, word, letter, crystal, rows_ in ((5.2, "isotactic", "uuuuuuuu", "only $m$", "yes", ("caps, bumpers,", "ropes")), (3.1, "syndiotactic", "udududud", "only $r$", "yes, other ones", ("rare", "")), (1.0, "atactic", "uduuddud", "$m$ and $r$", "no", ("sticky; in seals", "and in bitumen"))):
        words(c, 0.2, y + 0.85, name, pos="right")
        comb(c, 0.6, y, word, step=0.55, high=0.36, r=0.11)
        words(c, 5.4, y, letter, pos="right")
        words(c, 7.4, y, crystal, pos="right")
        lines(c, 10.6, y + (0.2 if rows_[1] else 0), [t for t in rows_ if t], pos="right")
