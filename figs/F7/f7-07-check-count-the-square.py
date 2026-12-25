"""F7, Chapter 7, fig:apt-count-square. For the check: a square with two red and two blue balls and its axes."""

from _f7_07 import DARK, TURN, ball, mark, page, polar

from chb.figlib import WIDE, figure


@figure("f7-07-check-count-the-square", size=(WIDE, 2.2), kind="drawing",
        alt="A flat square with two red balls at neighbouring corners and two blue balls at the others. In the middle is the filled square of a quarter turn. Four blue lines in the plane have the sign of a half turn: two through opposite corners and two through the middles of opposite sides.")
def count(c):
    page(c, WIDE, 2.2)
    at = (5.4, 2.79)
    for a in (0, 45, 90, 135):
        c.segment(polar(2.25, a, at), polar(2.25, a + 180, at), color=TURN, width=1.0)
        mark(c, polar(2.4, a, at), 2, 0.17)
    c.path([polar(1.6, 45 + 90 * k, at) for k in range(4)], closed=True, color=DARK, width=1.4)
    for k, letter in enumerate("RRBB"):
        ball(c, polar(1.6, 45 + 90 * k, at), letter, 0.32)
    mark(c, at, 4, 0.22)
