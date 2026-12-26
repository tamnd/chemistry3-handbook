"""B1, Chapter 10, fig:swe-three-ways. Glucose as an open chain, as a flat ring and as a chair."""

from _b1 import page
from _b1_10 import BETA, Chair, Flat, heading, ladder, say
from chb.figlib import FULL, figure

H = 2.0


@figure("b1-10-three-ways-to-draw", size=(FULL, H), kind="structure",
        alt="Glucose three times. Left: the open chain of Fischer with the numbers 1 to 6, CHO above, and the OH groups of carbon 2, 3, 4 and 5 right, left, right, right. Middle: the flat ring of Haworth with the same numbers. The OH groups of carbon 2 and 4 are down, that of carbon 3 is up, and the OH group of carbon 1 is up, in blue. Right: the chair with the same groups, all pointing outward.")
def f(c):
    page(c, FULL, H)
    ladder(c, 2.1, 2.55, "RLRR", step=0.68, arm=0.62, numbers=True)
    Flat(c, 6.75, 2.6, size=1.08, numbers=True, colours={1: BETA})
    Chair(c, 11.2, 2.6, size=0.9, numbers=True, colours={1: BETA})
    for x, w in ((2.1, "open chain"), (6.75, "flat ring"), (11.2, "chair")):
        heading(c, x, 4.8, w)
    say(c, 9.0, 0.35, "carbon 1 with its OH up: $\\beta$", BETA)
