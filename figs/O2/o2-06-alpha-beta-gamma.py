"""O2, Chapter 6, fig:alp-greek. The letters of the carbon atoms on both sides of C=O, in heptan-3-one."""

from _o2 import CENTRE, IN, OUT, page
from _o2_01 import S3 as S
from _o2_01 import middle, say, shape

from chb.figlib import FULL, figure

H = 1.75
M = shape("heptan-3-one", "CCC(=O)CCCC", [(-2 * S, 0), (-S, -0.5), (0, 0), (0, 1), (S, -0.5), (2 * S, 0), (3 * S, -0.5), (4 * S, 0)])
MARKS = ((5, "\\alpha", CENTRE), (6, "\\beta", IN), (7, "\\gamma", OUT), (2, "\\alpha", CENTRE), (1, "\\beta", IN))


@figure("o2-06-alpha-beta-gamma", size=(FULL, H), aspect="auto", kind="structure",
        alt="The skeleton of heptan-3-one. The carbon atom of C=O has no letter. To the right of it the carbon atoms have the letters alpha, beta and gamma, and the last one has none. To the left of it they have alpha and beta. Two arrows go outward from C=O.")
def greek(c):
    page(c, FULL, H)
    d = middle(c, M, 6.73, 2.55, 1.2)
    for n, words, ink in MARKS:
        p = d.atom(n)
        up = 1 if n in (6, 1) else -1
        c.circle(p, 0.09, color=None, fill=ink)
        c.label(p + (0, 0.42 * up), words, pos="center", color=ink)
    mid = d.atom(3)
    say(c, mid[0] + 0.28, mid[1] + 0.55, "begin here", "mutedtext", "right")
    y = 0.55
    c.arrow((mid[0] + 0.5, y), (d.atom(8)[0], y), color="muted", width=0.9)
    c.arrow((mid[0] - 0.5, y), (d.atom(1)[0], y), color="muted", width=0.9)
    say(c, mid[0], y, "C=O", "mutedtext")
