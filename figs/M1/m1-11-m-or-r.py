"""M1, Chapter 11, fig:tac-m-or-r. Two neighbours on one side are m, two on opposite sides are r. A chain of eight units with its seven letters, and the three words for three neighbours."""

from _m1_11 import GREY, comb, letters, page, words
from chb.figlib import FULL, figure


@figure("m1-11-m-or-r", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="On top two small chains of two units: both up is m, up and down is r. Below a chain of eight units with the letters m m r m r r m under it.")
def m_or_r(c):
    page(c, FULL, 2.7)
    for x, word, says_ in ((0.9, "uu", "the same side: $m$"), (7.4, "ud", "opposite sides: $r$")):
        xs = comb(c, x, 5.75, word, step=0.9, high=0.42, r=0.13)
        words(c, xs[-1] + 0.95, 5.75, says_, pos="right")
    word = "uuudduddu"
    xs = comb(c, 1.6, 3.4, word, step=1.2, high=0.5, r=0.14)
    letters(c, xs, 2.35, word)
    c.brace((xs[2] - 0.1, 1.95), (xs[0] + 0.1, 1.95))
    words(c, xs[1], 1.25, "$mm$")
    c.brace((xs[5] - 0.1, 1.95), (xs[3] + 0.1, 1.95))
    words(c, xs[4], 1.25, "$mr$")
    c.brace((xs[7] + 0.0, 1.95), (xs[5] + 0.1, 1.95))
    words(c, xs[6], 1.25, "$rm$ counts as $mr$")
    words(c, 0.2, 0.45, "three neighbours have two letters", pos="right", colour=GREY)
