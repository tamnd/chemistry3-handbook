"""O2, Chapter 6, fig:alp-ring. The enol of pentane-2,4-dione with its hydrogen bond."""

from _o2 import CENTRE, page
from _o2_01 import say
from _o2_06 import HOP, RING, forms

from chb.figlib import FULL, figure

H = 2.3


@figure("o2-06-enol-in-a-ring-of-hydrogen-bond", size=(FULL, H), aspect="auto", kind="structure",
        alt="The enol of pentane-2,4-dione. Its O-H points to the other oxygen atom, and a dashed line joins H and O. With this line the atoms O, H, O, C, C and C close a ring of six. Lines name the hydrogen bond, the four atoms with one cloud, and the C=O that stays.")
def ring(c):
    page(c, FULL, H)
    d = forms(c, RING, 6.7, 2.9, 1.35, 4, r=0.25)
    h, o = d.atom(4), d.atom(8)
    u = (o - h) / ((o - h) @ (o - h)) ** 0.5
    c.segment(h + 0.24 * u, o - 0.26 * u, color=HOP, width=1.4, dash="dashed")
    say(c, h[0], h[1] + 0.75, "hydrogen bond", HOP)
    p, q = d.atom(8), d.atom(7)
    m = (p + q) / 2
    c.segment(m + (0.2, 0.0), (9.0, m[1]), color="muted", width=0.6)
    say(c, 9.1, m[1], "one C=O stays", pos="right")
    m = (d.atom(2) + d.atom(5)) / 2
    c.segment(m + (-0.15, -0.12), (4.35, 1.05), color="muted", width=0.6)
    say(c, 4.25, 1.0, r"C=C beside C=O:", CENTRE, "left")
    say(c, 4.25, 0.55, "four atoms, one cloud", CENTRE, "left")
