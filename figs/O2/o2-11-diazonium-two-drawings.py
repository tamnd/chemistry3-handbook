"""O2, Chapter 11, fig:dzn-diazonium. The benzenediazonium ion in two drawings with all lone pairs."""

from _o2 import page
from _o2_11 import CENTRE, Ring, at_angle, bond, group, pair, panel, plus, same, say, tint

from chb.figlib import FULL, figure

H = 1.8
B = 0.72


@figure("o2-11-diazonium-two-drawings", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two drawings of one ion with a double arrow between them. Left, in a frame: a ring, a single bond to nitrogen with a plus, a triple bond to a second nitrogen with one lone pair. "
            "Right: the same atoms with a double bond between the nitrogen atoms, a lone pair on the inner one, and on the outer one a lone pair and the plus. The outer one has six electrons.")
def two(c):
    page(c, FULL, H)
    y = 2.75
    panel(c, 0.1, 0.12, 6.0, 4.45, CENTRE, tint(CENTRE, 0.93), 1.2)
    r = Ring(c, 1.35, y, B, turn=-90)
    n, m = r.out(1), r.out(1, 2.3)
    bond(c, r[1], n, first=0)
    bond(c, n, m, 3)
    group(c, n, "N")
    group(c, m, "N")
    plus(c, n + (0.0, 0.32))
    pair(c, m, 0)
    say(c, 3.05, 1.0, "each N has eight electrons")
    say(c, 3.05, 0.5, "this drawing counts most")
    same(c, 6.75, y, 0.7)
    r = Ring(c, 8.75, y, B, turn=-90)
    n = r.out(1)
    m = n + 1.25 * B * at_angle(0)
    bond(c, r[1], n, first=0)
    bond(c, n, m, 2)
    group(c, n, "N")
    group(c, m, "N")
    pair(c, n, 90)
    pair(c, m, 0)
    plus(c, m + (0.0, 0.32))
    say(c, 10.3, 1.0, "the outer N has only six electrons")
    say(c, 10.3, 0.5, "it is poor: here a pair can come in")
