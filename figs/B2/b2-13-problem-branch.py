"""B2, Chapter 13, problem branch."""

from _b2_13 import GREY, page, words
from _b2_ideas import box, link

from chb.figlib import FULL, figure

H = 1.9


@figure("b2-13-problem-branch", size=(FULL, H), kind="drawing",
        alt="A road from a start at 100 through gate 1 with the resistance 5 to a fork with a question mark. From the fork gate 2 leads up to an end at 0 and gate 3 leads down to another end at 0, each with the resistance 10.")
def f(c):
    page(c, FULL, H)
    a, b, p, q = (box(c, u, v, w, 0.85, t, GREY) for u, v, w, t in ((1.3, 2.4, 1.9, "start 100"), (6.0, 2.4, 1.7, "fork ?"), (11.6, 3.75, 2.4, "product, 0"), (11.6, 1.05, 2.4, "product, 0")))
    link(c, a, b, "gate 1: 5", width=1.8)
    link(c, b, p, width=1.8)
    link(c, b, q, width=1.8)
    words(c, 8.4, 3.65, "gate 2: 10", GREY)
    words(c, 8.4, 1.15, "gate 3: 10", GREY)
