"""O2, Chapter 10, fig:dir-coat. A benzoyl ring before and after the reduction, and bromine at each moment."""

from _o2 import page
from _o2_10 import CENTRE, IN, OUT, Ring, arrow, benzoyl, block, say

from chb.figlib import FULL, figure

H = 3.4
B = 0.5


@figure("o2-10-guest-that-turns-coat", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two rows. Above, the ring with C=O and a second ring: blue arrows point at the meta places, and bromine and then a reduction lead to a product with bromine at meta. Below, after the reduction the ring holds CH2 with a second ring: blue arrows point at ortho and para, and bromine leads to a product with bromine at para.")
def coat(c):
    page(c, FULL, H)
    for y, ketone, places, words, end in ((6.1, True, (3, 5), ("bromine,", "then a reduction"), 3), (1.8, False, (2, 4, 6), ("bromine", ""), 4)):
        r = Ring(c, 2.2, y - 0.2, B)
        benzoyl(c, r, 1, ketone=ketone, colour=OUT if ketone else CENTRE)
        for k in places:
            block(c, r.out(k, 1.35), r.out(k, 0.3), 0.09, IN)
        arrow(c, (5.3, y), (8.0, y), *words)
        r = Ring(c, 9.6, y - 0.2, B)
        benzoyl(c, r, 1, ketone=False, colour=CENTRE)
        r.guest(end, "Br", IN)
        say(c, 11.6, y - 0.2, r"\textit{meta}" if ketone else r"\textit{para}, and \textit{ortho}", pos="right")
    arrow(c, (3.6, 4.6), (3.6, 3.7), colour=CENTRE, width=1.4)
    say(c, 3.85, 4.15, "a reduction: C=O becomes CH$_2$", CENTRE, "right")
