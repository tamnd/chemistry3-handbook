"""M1, Chapter 9, fig:cop-feed-to-stay-constant. The idea of the feed: what flows in has the share of the chain that forms."""

import random

from _m1_09 import GREY, THREE, bead, beads, page, words
from chb.figlib import FULL, figure


@figure("m1-09-feed-to-stay-constant", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Left: a vessel with as many A as B. Into it goes a mixture with four A for one B, and out of the monomer mixture go chains with four A for one B. The mixture stays half and half.")
def feed_to_stay_constant(c):
    page(c, FULL, 2.7)
    c.path([(3.9, 5.1), (3.9, 1.9), (4.2, 1.55), (7.4, 1.55), (7.7, 1.9), (7.7, 5.1)], color=GREY, width=1.8)
    dice = random.Random(8)
    kinds = list("ab" * 9)
    dice.shuffle(kinds)
    for k, kind in enumerate(kinds):
        bead(c, (4.35 + 0.58 * (k % 6) + 0.1 * (k // 6 % 2), 2.2 + 0.6 * (k // 6)), kind, r=0.14)
    words(c, 5.8, 0.9, "stays at 1 A to 1 B")
    for k, kind in enumerate("aabaa"):
        bead(c, (0.75 + 0.42 * k, 5.9), kind, r=0.14)
    words(c, 1.6, 5.3, "flows in: 4 A to 1 B")
    c.arrow((3.0, 5.9), (5.0, 5.0), color=THREE, width=1.5)
    c.arrow((7.0, 3.6), (9.0, 3.6), color=THREE, width=1.5)
    beads(c, 9.4, 3.6, "aabaaaabaa", step=0.34, r=0.12)
    words(c, 10.9, 3.0, "becomes chain: 4 A to 1 B")
