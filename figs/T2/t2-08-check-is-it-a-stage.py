"""T2, Chapter 8, fig:eqs-check-is-it-a-stage. Four boxes for a question."""

from _t2 import MOLECULES, STILL, WATER
from _t2_08 import SUGAR, funnel, page, pot, shirt, tint, words

from chb.figlib import FULL, figure


@figure("t2-08-check-is-it-a-stage", size=(FULL, 2.5), kind="drawing",
        alt="Four boxes with letters. (a) A closed pot with vapour and liquid, one pipe for each. (b) Two streams that join into one. "
            "(c) A settled funnel with two layers. (d) Water that runs fast over a cloth.")
def views(c):
    page(c, FULL, 2.5)
    for x, n in ((1.75, "(a)"), (5.05, "(b)"), (8.4, "(c)"), (11.6, "(d)")):
        words(c, x, 5.85, n)
    pot(c, 0.9, 1.7, 1.7, 2.9, 0.45)
    c.path([(1.75, 4.6), (1.75, 5.2), (2.9, 5.2)], color=WATER, width=1.5, arrow="->")
    c.arrow((2.6, 2.1), (3.2, 2.1), color=STILL, width=1.5)
    words(c, 1.75, 0.55, "waits for an hour", colour="mutedtext")
    c.path([(3.9, 4.6), (5.0, 3.1), (6.3, 3.1)], color=WATER, width=3.0, arrow="->")
    c.path([(3.9, 1.6), (5.0, 3.1)], color=SUGAR, width=3.0)
    words(c, 5.05, 0.55, "joins", colour="mutedtext")
    funnel(c, 8.4, 1.3, 1.9, 3.9, tint(MOLECULES, 0.7), tint(WATER, 0.6))
    words(c, 8.4, 0.55, "shaken, then settled", colour="mutedtext")
    shirt(c, 11.6, 3.0, 1.7, 0.8)
    for x in (10.75, 11.1, 11.45, 11.8, 12.15, 12.5):
        c.arrow((x, 5.2), (x - 0.02, 1.6), color=WATER, width=1.1)
    words(c, 11.6, 0.55, "runs past in a second", colour="mutedtext")
