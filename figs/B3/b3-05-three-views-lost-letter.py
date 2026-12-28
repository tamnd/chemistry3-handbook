"""B3, Chapter 5, fig:dmg-three-views. A lost letter for the eye, as a molecule and on paper. The numbers follow from 5000 purines in a day among 6.2 thousand million."""

from _b3 import EDGE, GREY, WATER, page, tint
from _b3_01 import panel
from _b3_05 import HOT, comb, words
from _b3_strand import base

WAIT = 6.2e9 / 5000 / 365.25            # years
from chb.figlib import FULL, figure


@figure("b3-05-three-views-lost-letter", size=(FULL, 2.95), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a closed glass tube with a clear liquid. The molecule: a strand of five sugars, and the one in the middle has no letter; its letter G lies beside it. On paper: the rate constant 9 times 10 to the minus 12 per second, and the waiting time of 3400 years.")
def three_views_lost_letter(c):
    page(c, FULL, 2.95)
    for (a, b), title in (((0.1, 3.4), "for the eye"), ((3.6, 8.5), "the molecule"), ((8.7, 13.4), "on paper")):
        panel(c, a, 0.15, b, 7.35, GREY, 0.96)
        words(c, (a + b) / 2, 6.95, title)
    c.polygon([(1.3, 1.6), (1.36, 1.2), (1.55, 0.95), (1.95, 0.95), (2.14, 1.2), (2.2, 1.6), (2.2, 4.3), (1.3, 4.3)], fill=tint(WATER, 0.3), color=None)
    c.path([(1.3, 5.7), (1.3, 1.6), (1.36, 1.2), (1.55, 0.95), (1.95, 0.95), (2.14, 1.2), (2.2, 1.6), (2.2, 5.7)], color=EDGE, width=1.4)
    c.segment((1.3, 4.3), (2.2, 4.3), color="#7FB0D3", width=1.0)
    c.polygon([(1.15, 5.7), (2.35, 5.7), (2.35, 6.2), (1.15, 6.2)], fill="#94A3B8", color=EDGE, width=1.2)
    words(c, 1.75, 0.5, "nothing to see")
    xs = comb(c, 4.68, 3.4, "CA_TC", pitch=0.72, width=0.55)
    c.arrow((xs[2], 3.75), (xs[2], 4.85), color=HOT, width=1.3)
    base(c, xs[2], 4.95, "G", True, 0.55)
    words(c, 6.05, 2.45, "a sugar without")
    words(c, 6.05, 2.0, "its letter")
    words(c, 11.05, 5.5, r"$k = 9\times 10^{-12}\ \mathrm{s^{-1}}$")
    words(c, 11.05, 4.35, "one letter waits")
    words(c, 11.05, 3.9, f"{100 * round(WAIT / 100):d} years")
    words(c, 11.05, 2.75, "one cell loses")
    words(c, 11.05, 2.3, "5000 in a day")
