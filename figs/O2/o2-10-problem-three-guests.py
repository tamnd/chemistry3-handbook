"""O2, Chapter 10, fig:dir-problem-three. Three rings with two guests, and their free places as empty circles."""

from _o2 import page
from _o2_10 import GREY, Ring, tag

from chb.figlib import FULL, figure

H = 2.0
RINGS = (("A", "CH3", 3, "CH3"), ("B", "CH3", 4, "Cl"), ("C", "CH3", 4, "CH3"))


@figure("o2-10-problem-three-guests", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rings with the letters A, B and C. A has two CH3 groups two places apart, B has CH3 and Cl opposite each other, C has two CH3 groups opposite each other. An empty circle stands at each of the four free places.")
def three(c):
    page(c, FULL, H)
    for i, (letter, one, where, two) in enumerate(RINGS):
        x = 2.1 + 4.6 * i
        r = Ring(c, x, 2.75, 0.68)
        r.guest(1, one)
        r.guest(where, two)
        for k in range(2, 7):
            if k != where:
                c.circle(r.out(k, 0.42), 0.2, color=GREY, width=0.9, fill="white")
        tag(c, letter, x, 0.4)
