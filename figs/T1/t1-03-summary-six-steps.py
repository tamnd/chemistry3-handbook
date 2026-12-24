"""T1, Chapter 3, summary. The sentence, the six steps and the count on one card."""

from _t1 import GREY, page, tint, words
from _t1_02 import card

from chb.figlib import FULL, figure

H = 3.0
STEPS = (("1", "draw"), ("2", "choose a line"), ("3", "choose a basis"), ("4", "write what you know"), ("5", "count"), ("6", "solve and check"))


@figure("t1-03-summary-six-steps", size=(FULL, H), kind="drawing",
        alt="A card in three parts. At the top the sentence: stored is in minus out plus made minus used up. Left below it the six steps: draw, choose a line, choose a basis, write what you know, count, solve and check. Right the count: unknown numbers minus new equations. Zero is one answer, more than zero means that a number is missing, less than zero is a test.")
def way(c):
    page(c, FULL, H)
    card(c, 0.15, 5.65, 13.3, 7.45)
    for x, t in ((1.6, "stored"), (2.95, "$=$"), (3.9, "in"), (4.75, "$-$"), (5.7, "out"), (6.7, "$+$"), (7.85, "made"), (9.0, "$-$"), (10.4, "used up")):
        words(c, x, 6.75, t, size="large")
    words(c, 4.8, 6.05, "for the whole mass", colour="mutedtext")
    words(c, 9.1, 6.05, "for one substance", colour="mutedtext")
    c.segment((3.4, 6.33), (6.2, 6.33), color=GREY, width=0.9)
    c.segment((6.45, 6.33), (11.6, 6.33), color=GREY, width=0.9)
    card(c, 0.15, 0.2, 6.55, 5.35)
    for k, (n, t) in enumerate(STEPS):
        y = 4.8 - 0.8 * k
        c.circle((0.8, y), 0.29, width=1.0, fill=tint(GREY, 0.75))
        words(c, 0.8, y, n)
        words(c, 1.35, y, t, pos="right")
    card(c, 6.85, 0.2, 13.3, 5.35)
    words(c, 7.2, 4.8, "unknown numbers", pos="right")
    words(c, 7.2, 4.2, "minus new equations", pos="right")
    c.segment((7.2, 3.8), (12.9, 3.8), width=0.9)
    for y, n, t in ((3.1, "$0$", "one answer"), (2.1, "$1,2$", "something is missing"), (1.1, "$-1$", "a test, or a mistake")):
        words(c, 7.7, y, n)
        words(c, 8.5, y, t, pos="right")
