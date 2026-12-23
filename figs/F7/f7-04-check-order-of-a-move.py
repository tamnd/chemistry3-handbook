"""F7, Chapter 4, fig:mtb-order-check. For the check: the eight moves of a square."""

from _f7 import MIRROR, TURN, around, mark, page
from _f7_01 import DARK, PAPER, polar

from chb.figlib import WIDE, figure


@figure("f7-04-check-order-of-a-move", size=(WIDE, 1.95), kind="drawing",
        alt="Two squares. On the left a square with a filled square at its centre and three blue arrows for turns by 90, 180 and 270 degrees. On the right the same square with four broken orange lines: two through corners and two through the middles of sides.")
def orders(c):
    page(c, WIDE, 1.95)
    for x in (2.7, 8.1):
        c.path([polar(1.5, a, (x, 2.45)) for a in (45, 135, 225, 315)], closed=True, color=DARK, fill=PAPER, width=1.2)
    at = (2.7, 2.45)
    mark(c, at, 4, 0.18)
    for r, by, name in ((0.42, 90, "C_4"), (0.66, 180, "C_2"), (0.9, 270, "C_4^3")):
        around(c, at, r, 0, by, TURN, 1.2)
    for p, name in (((4.35, 3.0), "C_4"), ((1.0, 2.45), "C_2"), ((2.7, 0.75), "C_4^3")):
        c.label(p, name, pos="center", color=TURN, size="small")
    for k, name in enumerate(("m_1", "m_2", "m_3", "m_4")):
        a = 45 * k
        c.segment(polar(1.85, a, (8.1, 2.45)), polar(1.85, a + 180, (8.1, 2.45)), color=MIRROR, width=1.3, dash="dashed")
        c.label(polar(2.15, a, (8.1, 2.45)), name, pos="center", color=MIRROR, size="small")
