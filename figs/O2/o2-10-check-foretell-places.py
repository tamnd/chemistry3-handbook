"""O2, Chapter 10, fig:dir-check-places. Six rings with one guest each."""

from _o2 import page
from _o2_10 import Ring, tag, umbrella

from chb.figlib import FULL, figure

H = 1.6
GUESTS = ("CH3", "CO2CH3", "OCH3", "Cl", "N(CH3)3+", None)


@figure("o2-10-check-foretell-places", size=(FULL, H), aspect="auto", kind="structure",
        alt="Six rings with the letters A to F and one guest each: A CH3, B CO2CH3, C OCH3, D Cl, E N(CH3)3 with a plus, F C(CH3)3.")
def check(c):
    page(c, FULL, H)
    for k, guest in enumerate(GUESTS):
        x = 0.95 + 2.2 * k
        r = Ring(c, x, 1.75, 0.58)
        if guest:
            r.guest(1, guest)
        else:
            umbrella(c, r, 1)
        tag(c, "ABCDEF"[k], x, 0.45)
