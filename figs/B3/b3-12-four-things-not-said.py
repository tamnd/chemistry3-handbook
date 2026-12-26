"""B3, Chapter 12, fig:pcr-four-things. What a crossing point says, and four things that it does not say."""

from _b3 import GREY, RIGHT, WRONG, page
from _b3_01 import panel, words
from _b3_12 import SHORT_ONE, TO_LEFT, TO_RIGHT, rungs, way
from chb.figlib import FULL, figure

FOUR = (("Living or dead?", "a text is no life"), ("Much or little?", "a yes has no size"), ("Here or elsewhere?", "a trace can travel"), ("The whole or a piece?", "only what lies between"))


@figure("b3-12-four-things-not-said", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Above a box with a short double strand and its two primers. It says: there was a text between these two primers in the glass. Below four boxes with questions that the curve does not answer: living or dead, much or little, here or elsewhere, the whole or a piece.")
def four_things(c):
    page(c, FULL, 2.8)
    panel(c, 0.1, 4.05, 13.5, 6.95, RIGHT, 0.92)
    words(c, 6.8, 6.55, "What the curve says", colour=RIGHT)
    rungs(c, 4.8, 8.8, 5.3, 5.6)
    way(c, 4.8, 8.8, 5.66, SHORT_ONE)
    way(c, 8.8, 4.8, 5.24, SHORT_ONE, under=True)
    way(c, 4.8, 5.6, 5.66, TO_RIGHT)
    way(c, 8.8, 8.0, 5.24, TO_LEFT, under=True)
    words(c, 6.8, 4.5, "In this glass there was a text that both primers fit.")
    words(c, 6.8, 3.55, "What it does not say", colour=WRONG)
    for k, (ask, why) in enumerate(FOUR):
        x = 0.1 + 6.8 * (k % 2)
        y = 1.75 - 1.6 * (k // 2)
        panel(c, x, y, x + 6.6, y + 1.4, WRONG, 0.96)
        words(c, x + 3.3, y + 0.95, ask)
        words(c, x + 3.3, y + 0.42, why, colour=GREY)
