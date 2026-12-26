"""O2, Chapter 10, fig:dir-check-electrophile. Five products for the check question."""

from _o2 import page
from _o2_10 import Ring, benzoyl, chain, tag, umbrella

from chb.figlib import FULL, figure

H = 1.75
B = 0.52


@figure("o2-10-check-name-the-electrophile", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five rings with the letters A to E. A has Br, B has C=O with a second ring, C has SO3H, D has C(CH3)3, and E has a chain CH2-CH(CH3)2.")
def check(c):
    page(c, FULL, H)
    for letter, x in zip("ABCDE", (1.0, 3.35, 6.8, 9.3, 11.8), strict=True):
        r = Ring(c, x, 1.75, B)
        if letter == "A":
            r.guest(1, "Br")
        elif letter == "B":
            benzoyl(c, r, 1)
        elif letter == "C":
            r.guest(1, "SO3H")
        elif letter == "D":
            umbrella(c, r, 1)
        else:
            chain(c, r, 1)
        tag(c, letter, x, 0.4)
