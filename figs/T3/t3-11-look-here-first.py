"""T3, Chapter 11, fig:fpr-look-here. The plan of the chapter: one job, two things, one crossing, three questions."""

from _t3 import MASS, box, link, page, words
from _t3_11 import PAPER

from chb.figlib import figure


@figure("t3-11-look-here-first", size=(5.3, 3.2), kind="drawing",
        alt="At the top one box: one job. Two arrows go to: a thing for one use, and a thing that lasts. Both lead to a box in the middle: after how many uses do they tie? Under it three boxes that can move the answer: who carries what is shared? Is the difference real? Who drew the line?")
def fig(c):
    page(c, 5.3, 3.2)
    job = box(c, 6.73, 7.45, 4.4, 0.85, "one job (11.1)", strong=True)
    a = box(c, 2.9, 5.85, 4.4, 0.85, "a thing for one use", MASS)
    b = box(c, 10.55, 5.85, 4.4, 0.85, "a thing that lasts", PAPER)
    tie = box(c, 6.73, 4.05, 6.6, 0.9, "after how many uses do they tie? (11.2)", strong=True)
    for x in (a, b):
        link(c, job, x)
        link(c, x, tie)
    for x, t in ((2.35, ["who carries what", "is shared? (11.3)"]), (6.73, ["is the difference", "real? (11.4)"]), (11.1, ["who drew the line,", "who paid? (11.5)"])):
        link(c, box(c, x, 1.8, 3.9, 1.3, t), tie)
    words(c, 6.73, 0.5, "The three boxes at the bottom can move the answer.", colour="mutedtext")
