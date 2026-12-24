"""O2, Chapter 10, fig:dir-both-ways. The ion with H and the sulfonic acid group on one carbon atom, between two rings."""

from _o2 import both, page
from _o2_10 import IN, OUT, Ring, say

from chb.figlib import FULL, figure

H = 2.35


@figure("o2-10-sulfonic-goes-both-ways", size=(FULL, H), aspect="auto", kind="structure",
        alt="In the middle an ion with H and SO3H on one carbon atom. On the left benzene, on the right benzenesulfonic acid, with double arrows between them. Much SO3 leads to the right, much water leads to the left.")
def ways(c):
    page(c, FULL, H)
    y = 2.9
    Ring(c, 1.5, y, 0.68)
    both(c, (3.0, y), 1.5)
    r = Ring(c, 6.7, y, 0.68, ((2, 3), (5, 6)))
    r.two(1, "H", "SO3H", (OUT, IN), 32)
    r.plus(4)
    both(c, (8.7, y), 1.5)
    r = Ring(c, 11.4, y, 0.68)
    r.guest(1, "SO3H", IN)
    say(c, 1.5, 1.45, "SO$_3$H has left")
    say(c, 6.7, 1.3, "one of the two will leave")
    say(c, 11.4, 1.45, "H has left")
    for x0, x1, x, words, colour in ((5.6, 1.2, 3.4, "much water, with acid", OUT), (7.8, 12.2, 10.0, r"much SO$_3$, no water", IN)):
        c.path([(x0, 0.75), (x1, 0.75)], color=colour, width=1.6, arrow="->")
        say(c, x, 0.4, words)
