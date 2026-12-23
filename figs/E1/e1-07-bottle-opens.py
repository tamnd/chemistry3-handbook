"""E1, Chapter 7, fig:bak-bottle-opens. The dissolved gas in a closed and in an open bottle, as a scheme."""

from _e1_07 import CRUST, page

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch

H = 3.0
IN = ((2.4, 1.3, 20), (3.9, 1.7, 70), (2.9, 2.4, 110), (4.1, 3.0, 10), (2.3, 3.3, 50), (3.3, 3.8, 160))
CLOSED = ((2.9, 5.2, 40), (3.5, 5.75, 120), (3.3, 6.3, 0))
OPEN = ((3.3, 5.6, 100), (2.4, 7.0, 30), (4.4, 6.7, 150))


def bottle(c, cap):
    side = [(1.6, 0.6), (1.6, 4.3), (2.45, 5.3), (2.45, 6.65)]
    c.path([(1.6, 0.6), (5.0, 0.6), (5.0, 4.3), (1.6, 4.3)], closed=True, color=None, fill=tint(CRUST, 0.78), layer=BACK)
    c.segment((1.6, 4.3), (5.0, 4.3), color=CRUST, width=0.8)
    c.path([*reversed(side), *[(6.6 - x, y) for x, y in side]], color="ink", width=1.4)
    if cap:
        c.path([(2.3, 6.65), (4.3, 6.65), (4.3, 7.15), (2.3, 7.15)], closed=True, color="ink", width=1.2, fill="light")


@figure("e1-07-bottle-opens", size=(FULL, H), panels=2, kind="particles",
        alt="Two bottles with a brown drink. In the closed one molecules of carbon dioxide are in the drink and three are under the cap, and one arrow goes up and one goes "
            "down at the surface. In the open one there are two arrows up and none down, and molecules fly out of the neck.")
def bottle_opens(a, b):
    for c, cap, out in ((a, True, CLOSED), (b, False, OPEN)):
        page(c, FULL / 2 - 0.1, H)
        bottle(c, cap)
        for x, y, turn in (*(IN if cap else IN[:5]), *out):
            ch.molecule(c, (x, y), "CO2", 0.17, turn)
        ways = ((2.25, 1), (4.35, -1)) if cap else ((2.25, 1), (4.35, 1))
        for x, d in ways:
            c.path([(x, 4.3 - 0.45 * d), (x, 4.3 + 0.5 * d)], color="#BE123C", width=1.3, arrow="->")
    a.text((5.15, 5.1), "out = in", pos="right", gap=0)
    b.text((5.15, 5.1), "only out", pos="right", gap=0)
