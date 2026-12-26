"""M1, Chapter 6, fig:gel-walk-on-the-tree. One step of the walk."""

from _m1_06 import ONE, TWO, arm, go, page, unit, words

from chb.figlib import FULL, figure


@figure("m1-06-walk-on-the-tree", size=(FULL, 2.3), kind="drawing",
        alt="An arrow comes from the left into a dot with three arms. Two arms lead to the right, one up and one down, and beside each stands the letter p. Behind the upper one there is a next dot with two more arms, and the lower one ends open.")
def walk_on_the_tree(c):
    page(c, FULL, 2.3)
    m = (4.4, 2.5)
    c.arrow((1.2, 2.5), (4.1, 2.5), color=TWO, width=2.4)
    words(c, 2.55, 2.9, "you come in here", TWO)
    up, low = go(m, 33, 3.0), go(m, -33, 3.0)
    c.segment(m, up, color="ink", width=1.6)
    for a in (33, -33):
        arm(c, up, a, 1.1, width=1.5, r=0.08)
    arm(c, m, -33, 1.6, width=1.6, r=0.1)
    unit(c, m, 0.24)
    unit(c, up, 0.24)
    c.label((5.35, 3.55), "p", pos="center")
    c.label((5.15, 1.5), "p", pos="center")
    words(c, 8.5, 4.13, "a link: walk on", ONE, pos="right")
    words(c, 6.1, 1.45, "no link: this way ends", pos="right", colour="mutedtext")
    c.label((10.9, 2.75), r"p + p = 2p", pos="center", color=TWO)
    words(c, 10.9, 2.25, "ways lead out, as a mean", TWO)
