"""P2, Chapter 11, fig:ele-problem-wrong-drawing. A drawing of the zinc and copper cell with its arrows turned around."""

from _p2_11 import BLUE, COPPER, ELECTRON, ZINC, electron
from _p2_11_cell import LEFT, RIGHT, TOP, WIDE_B, beakers, bridge, metals

from chb.figlib import FULL, figure
from chb.figlib import elements as el


@figure("p2-11-problem-wrong-drawing", size=(FULL, 2.8), kind="apparatus",
        alt="A drawing by a student of the cell with zinc on the left and copper on the right. In the wire the electrons go from the copper "
            "to the zinc. Zinc ions go to the zinc strip, copper ions leave the copper strip. In the bridge the plus ions "
            "move to the zinc side and the minus ions to the copper side.")
def wrong(c):
    beakers(c, ("#8895A1", BLUE), (0.92, 0.7))
    x0, x1, _, y1, w = bridge(c)
    a, b = metals(c, (ZINC, COPPER))
    c.path([(a, 3.6), (a, TOP), (b, TOP), (b, 3.6)], width=1.0)
    for x in (2.6, 4.7, 6.8):
        electron(c, (x, TOP), 0.17)
        c.arrow((x - 0.27, TOP), (x - 1.0, TOP), color=ELECTRON, width=1.1)
    y = y1 - w / 2
    c.circle((4.0, y), 0.21, width=0.6, fill="white")
    c.text((4.0, y), "$+$")
    c.arrow((3.72, y), (3.1, y), width=0.9)
    c.circle((5.0, y), 0.21, width=0.6, fill="white")
    c.text((5.0, y), "$-$")
    c.arrow((5.28, y), (5.9, y), width=0.9)
    el.atom(c, (LEFT + 2.35, 0.75), "Zn", r=0.42, charge=2)
    c.arrow((LEFT + 1.85, 0.75), (LEFT + 1.2, 0.75), width=0.9)
    el.atom(c, (RIGHT + 1.95, 0.75), "Cu", r=0.42, charge=2)
    c.arrow((RIGHT + 1.45, 0.75), (RIGHT + 0.8, 0.75), width=0.9)
    c.text((LEFT + WIDE_B / 2, -0.4), "zinc")
    c.text((RIGHT + WIDE_B / 2, -0.4), "copper")
