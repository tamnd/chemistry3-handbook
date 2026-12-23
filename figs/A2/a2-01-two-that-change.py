"""A2, Chapter 1, fig:clu-two-that-change. The two enols of the list and the molecules that they turn into."""

from _a2 import PROTON, page
from _a2_01 import draw, words

from chb.figlib import FULL, figure

H = 1.75


@figure("a2-01-two-that-change", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left: suspect 4, prop-1-en-2-ol, becomes suspect 2, propanone. Right: suspect 3, prop-1-en-1-ol, becomes suspect 1, propanal. In each pair the arrow to the right is long and "
            "the arrow to the left is short.")
def two_that_change(c):
    page(c, FULL, H)
    for x, a, b, na, nb in ((0.0, 4, 2, "prop-1-en-2-ol", "propanone"), (6.75, 3, 1, "prop-1-en-1-ol", "propanal")):
        draw(c, a, x + 1.35, 2.6, bond=0.62)
        draw(c, b, x + 5.1, 2.6, bond=0.62)
        for q, n, t in ((x + 1.35, a, na), (x + 5.1, b, nb)):
            words(c, q, 1.05, t)
            words(c, q, 0.5, f"number {n}", "mutedtext")
        c.arrow((x + 2.65, 2.65), (x + 4.05, 2.65), color="ink", width=1.1)
        c.arrow((x + 3.55, 2.4), (x + 3.15, 2.4), color="ink", width=1.1)
        words(c, x + 3.35, 3.1, "H moves", PROTON)
