"""O2, Chapter 10, fig:dir-check-plan. Three products with two groups each."""

from _o2 import page
from _o2_10 import Ring, benzoyl, tag, umbrella

from chb.figlib import FULL, figure

H = 2.0
B = 0.55


@figure("o2-10-check-plan-two", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rings. A has SO3H at the top and Br two places further on. B has a benzoyl group at the top and Br at the bottom. C has C(CH3)3 at the top and Br at the bottom.")
def check(c):
    page(c, FULL, H)
    for letter, x in zip("ABC", (2.0, 6.4, 11.3), strict=True):
        r = Ring(c, x, 2.55, B)
        if letter == "A":
            r.guest(1, "SO3H")
            r.guest(3, "Br")
        elif letter == "B":
            benzoyl(c, r, 1)
            r.guest(4, "Br")
        else:
            umbrella(c, r, 1)
            r.guest(4, "Br")
        tag(c, letter, x, 0.4)
