"""O2, Chapter 10, fig:dir-differ. 4-Methylanisole: the factors of its four free places as arrows, in powers of ten."""

import math

from _o2 import page
from _o2_10 import CENTRE, FACTOR, OUT, Ring, block, say

from chb.figlib import FULL, figure

H = 2.4
T, A = FACTOR["toluene"], FACTOR["anisole"]
BESIDE_O, BESIDE_C = A[0] * T[1], T[0] * A[1]                          # 445 300 and 727


@figure("o2-10-two-guests-differ", size=(FULL, H), aspect="auto", kind="structure",
        alt="A ring with OCH3 at the top and CH3 at the bottom. Two thick green arrows point at the places beside OCH3, with the factor 445 000. Two thinner brown arrows point at the places beside CH3, with the factor 727.")
def differ(c):
    page(c, FULL, H)
    r = Ring(c, 6.73, 3.05, 1.0)
    r.guest(1, "OCH3", CENTRE, 0.75)
    r.guest(4, "CH3", OUT, 0.75)
    for places, f, colour in (((2, 6), BESIDE_O, CENTRE), ((3, 5), BESIDE_C, OUT)):
        for k in places:
            block(c, r.out(k, 1.75), r.out(k, 0.2), 0.02 * math.log10(f) ** 1.75, colour)
    for k, words, colour in ((2, r"445\,000", CENTRE), (3, "727", OUT)):
        p = r.out(k, 1.95)
        say(c, p[0] + 0.05, p[1], words, colour, "right")
        q = r.out(8 - k, 1.95)
        say(c, q[0] - 0.05, q[1], words, colour, "left")
    say(c, 11.2, 0.4, "factor, benzene = 1")
