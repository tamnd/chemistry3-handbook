"""O2, Chapter 10, fig:dir-check-order. Five rings to put in order."""

from _o2 import page
from _o2_10 import Ring, tag

from chb.figlib import FULL, figure

H = 1.6


@figure("o2-10-check-order-the-rings", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five rings with the letters A to E: A with Cl, B with OCH3, C with no guest, D with CO2CH3, E with CH3.")
def check(c):
    page(c, FULL, H)
    for k, guest in enumerate(("Cl", "OCH3", None, "CO2CH3", "CH3")):
        x = 1.2 + 2.7 * k
        r = Ring(c, x, 1.75, 0.6)
        if guest:
            r.guest(1, guest)
        tag(c, "ABCDE"[k], x, 0.42)
