"""O2, Chapter 10, fig:dir-opening. Two rings with one guest each, and the ways of a newcomer to the free places."""

from _o2 import page
from _o2_10 import CENTRE, FACTOR, IN, OUT, Ring, block, group, say, shares

from chb.figlib import FULL, figure

H = 2.75
o, m, p = shares(*FACTOR["toluene"])
LEFT = {2: o / 2, 3: m / 2, 4: p, 5: m / 2, 6: o / 2}                    # measured, for each place
RIGHT = {2: 12, 3: 34, 4: 6, 5: 34, 6: 12}                              # for the eye


@figure("o2-10-opening-two-rings", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two rings of six carbon atoms. The left one has a CH3 group at the top. Wide blue arrows from the letter E go to the two places beside it and to the place opposite, and hair-thin ones to the two places between. "
            "The right one has a CO2CH3 group at the top. Here the wide arrows go to the two places between, and thin ones to the others.")
def opening(c):
    page(c, FULL, H)
    for x, guest, widths, colour in ((3.4, "CH3", LEFT, CENTRE), (10.0, "CO2CH3", RIGHT, OUT)):
        r = Ring(c, x, 3.95, 0.95, width=1.2)
        r.guest(1, guest, colour, far=0.8)
        for k, w in widths.items():
            block(c, r.out(k, 1.62), r.out(k, 0.22), 0.012 * w + 0.012, IN)
            group(c, r.out(k, 1.88), "E", colour=IN)
    say(c, 3.4, 0.35, "a guest that sends beside and opposite")
    say(c, 10.0, 0.35, "a guest that sends to the places between")
