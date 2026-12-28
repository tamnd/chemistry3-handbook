"""M1, Chapter 14: six questions to the sentence nine percent recycled."""

from _m1_14 import RIGHT, WRONG, box, hook, link, page, words

from chb.figlib import FULL, figure

H = 2.75


@figure("m1-14-what-the-number-hides", size=(FULL, H), aspect="auto", kind="drawing",
        alt="In the middle a box with the words 9 percent recycled. On the left three questions with an answer: a share of what, of all "
             "waste; since when, 1950 to 2015; how often, mostly once. On the right three questions with no answer: into what, how good, and "
             "what about today.")
def hides(c):
    page(c, FULL, H)
    m = box(c, 6.73, 3.5, 2.5, 1.3, ("nine percent", "recycled"), "#1D4ED8", True)
    for k, (ask, reply) in enumerate((("A share of what?", "of all plastic waste"), ("Of which years?", "1950 to 2015"), ("How often?", "nine tenths of it once"))):
        y = 5.6 - 2.1 * k
        b = box(c, 2.2, y, 3.9, 1.3, (ask, reply), RIGHT)
        link(c, b, m, colour="muted")
        hook(c, 0.55, y + 0.4, 0.14)
    for k, (ask, reply) in enumerate((("Into what?", "bottle or bench"), ("How good was it?", "length of the chains"), ("And today?", "a mean over 65 years"))):
        y = 5.6 - 2.1 * k
        b = box(c, 11.26, y, 3.9, 1.3, (ask, reply), WRONG)
        link(c, b, m, colour="muted")
        words(c, 9.62, y + 0.4, "?", WRONG)
    words(c, 2.2, 0.35, "the paper says it", RIGHT)
    words(c, 11.26, 0.35, "the number does not say it", WRONG)
