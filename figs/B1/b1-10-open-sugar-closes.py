"""B1, Chapter 10, fig:swe-closes. The OH of carbon 5 adds to the C=O of carbon 1: two arrows, and then water carries the proton."""

from _b1 import page
from _b1_10 import ALPHA, GREY, Open, arrow, bent, say
from chb.figlib import FULL, figure

H = 2.2


def sign(c, p, plus):
    c.circle(p, 0.13, color="ink", width=0.6, fill="white")
    c.segment((p[0] - 0.07, p[1]), (p[0] + 0.07, p[1]), color="ink", width=0.8)
    if plus:
        c.segment((p[0], p[1] - 0.07), (p[0], p[1] + 0.07), color="ink", width=0.8)


@figure("b1-10-open-sugar-closes", size=(FULL, H), kind="mechanism",
        alt="Three drawings of glucose. In the first the chain is bent, with an OH at carbon 5 and a C=O at carbon 1. One curved arrow goes from two dots at the oxygen atom of carbon 5 to carbon 1, and one from the C=O to its oxygen atom. In the second the ring is closed by a new bond, with a plus at the ring oxygen atom and a minus at the other one. In the third water has carried the proton, and carbon 1 has an OH.")
def f(c):
    page(c, FULL, H)
    a = Open(c, 1.95, 2.75, 1.12)
    for d in ((0.2, 0.05), (0.24, -0.08)):
        c.circle(a["O"] + d, 0.03, color=None, fill="ink")
    bent(c, a["O"] + (0.32, -0.04), a[1] + (-0.08, 0.2), 0.22)
    bent(c, a[1] + (0.1, 0.42), a.o1 + (0.22, 0.02), -0.3)
    arrow(c, (4.05, 2.65), (4.85, 2.65))
    b = Open(c, 6.5, 2.75, 1.12, bond=True, double=False)
    sign(c, b["O"] + (-0.32, 0.2), True)
    sign(c, b.o1 + (0.28, 0.2), False)
    arrow(c, (8.55, 2.65), (9.45, 2.65), GREY)
    say(c, 9.0, 3.0, "water", GREY)
    Open(c, 11.05, 2.75, 1.12, bond=True, double=False, o5="O", o1="OH")
    for x, words in ((1.95, "the chain bends"), (6.5, "a new bond"), (11.05, "a ring of six")):
        say(c, x, 0.95, words, ALPHA if x == 6.5 else "ink")
    say(c, 13.25, 0.3, "the OH groups of carbon 2, 3 and 4 are left out", GREY, "left")
