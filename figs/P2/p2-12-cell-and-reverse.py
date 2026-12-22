"""P2, Chapter 12, fig:cor-cell-and-reverse. The cell of zinc and copper, and the same cell with a source against it."""

from _p2_12 import COPPER, ZINC
from _p2_12_push import moving, plate, source, tank, wall

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import physics as ph

BLUE = "#1F6FB8"


def cell(c, x, pushed):
    tank(c, x, 0, 3.0, 2.6, "muted", 0.93)
    tank(c, x + 3.0, 0, 3.0, 2.6, BLUE, 0.6)
    wall(c, x + 3.0, 0, 2.9)
    plate(c, x + 0.5, 0.3, x + 0.95, 3.5, ZINC)
    plate(c, x + 5.05, 0.3, x + 5.5, 3.5, COPPER)
    a, b, m, y = x + 0.72, x + 5.28, x + 3.0, 4.6
    ph.wire(c, [(a, 3.5), (a, y), (m - 0.5, y)])
    ph.wire(c, [(m + 0.5, y), (b, y), (b, 3.5)])
    if pushed:
        source(c, m, y, 0.5)
        moving(c, m - 0.75, a + 0.15, y)
        moving(c, b - 0.15, m + 0.75, y)
    else:
        ph.lamp(c, (m - 0.5, y), (m + 0.5, y), r=0.35)
        moving(c, a + 0.15, m - 0.75, y)
        moving(c, m + 0.75, b - 0.15, y)
    away, back = ((x + 1.05, 1.3), (x + 1.5, 1.3)), ((x + 4.5, 1.3), (x + 4.95, 1.3))
    el.atom(c, (x + 1.95, 1.3), "Zn", r=0.4, charge=2)
    el.atom(c, (x + 4.05, 1.3), "Cu", r=0.4, charge=2)
    c.arrow(*(away[::-1] if pushed else away), width=1.0)
    c.arrow(*(back[::-1] if pushed else back), width=1.0)
    c.text((x + 1.3, -0.4), "zinc grows" if pushed else "zinc goes")
    c.text((x + 4.7, -0.4), "copper goes" if pushed else "copper grows")


@figure("p2-12-cell-and-reverse", size=(FULL, 2.6), kind="apparatus",
        alt="Two cells of zinc and copper. In the left one a lamp is in the wire. Electrons go from zinc to copper, zinc "
            "ions leave the zinc and copper ions land on the copper. In the right one a battery with a higher voltage is "
            "in the place of the lamp. Its minus side is joined to the zinc, and each arrow is turned round: electrons go "
            "to the zinc, zinc ions land and copper ions leave.")
def two(c):
    cell(c, 0, False)
    cell(c, 7.6, True)
    c.text((3.0, 5.75), "it runs by itself: 1.10 V")
    c.text((10.6, 5.75), "it is pushed: more than 1.10 V")
