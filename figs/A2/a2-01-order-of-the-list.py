"""A2, Chapter 1, fig:clu-order. The questions for C3H6O in their fixed order, as a tree with the number of molecules at each end."""

from _a2 import CARBON, page
from _a2_01 import words
from _a2_ideas import box, link

from chb.figlib import FULL, figure

H = 3.0
LEAVES = (("on any carbon", 2, "1, 2"), ("O as OH", 3, "3, 4, 5"), ("O between C", 1, "6"), ("O outside", 1, "7"), ("O in the ring", 2, "8, 9"))
assert sum(n for _, n, _ in LEAVES) == 9


@figure("a2-01-order-of-the-list", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A tree. C3H6O with D = 1 splits into three ways to spend it: C=O, C=C or a ring. C=O gives 2 molecules. C=C with OH gives 3, with O between carbon atoms 1. A ring with O "
            "outside gives 1, with O in the ring 2. The sum is 9.")
def order(c):
    page(c, FULL, H)
    top = box(c, 6.7, 7.0, 3.4, 0.8, "C$_3$H$_6$O,  $D = 1$", CARBON, strong=True)
    xs = [1.35 + 2.68 * k for k in range(5)]
    mids = [xs[0], (xs[1] + xs[2]) / 2, (xs[3] + xs[4]) / 2]
    ways = [box(c, m, 5.1, w, 0.8, t) for m, t, w in zip(mids, ("C=O", "C=C", "a ring"), (2.2, 2.6, 2.6), strict=True)]
    for w in ways:
        link(c, top, w)
    words(c, 13.3, 6.1, "spend $D$", "mutedtext", pos="left")
    words(c, 13.3, 4.1, "place O", "mutedtext", pos="left")
    for k, (t, n, who) in enumerate(LEAVES):
        up = ways[0 if k == 0 else 1 if k < 3 else 2]
        leaf = box(c, xs[k], 3.05, 2.45, 0.8, t)
        link(c, up, leaf)
        c.circle((xs[k], 1.85), 0.34, color=CARBON, width=1.3, fill="white")
        words(c, xs[k], 1.85, str(n), CARBON)
        words(c, xs[k], 1.15, ("numbers " if "," in who else "number ") + who, "mutedtext")
        if k:
            words(c, (xs[k - 1] + xs[k]) / 2, 1.85, "+", "mutedtext")
    words(c, 6.7, 0.35, "2 + 3 + 1 + 1 + 2 = 9")
