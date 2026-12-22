"""P2, Chapter 11, fig:ele-problem-particles. A copper wire among silver ions, before; the reader draws the box after."""

from _p2_11 import BLUE

from chb.figlib import BACK, WIDE, figure, tint
from chb.figlib import elements as el

IONS = [(2.0, 0.55), (3.3, 1.2), (2.3, 2.1), (3.9, 2.35), (3.65, 0.5), (2.9, 3.05)]
WIRE = [(0.45 + 0.62 * (k % 2), 0.42 + 0.75 * (k // 2)) for k in range(8)]
assert len(IONS) == 6 and len(WIRE) == 8


@figure("p2-11-problem-particles", size=(WIDE, 2.5), kind="particles",
        alt="Two boxes. In the left one, before the reaction, eight copper atoms stand together as a piece of wire, and six silver "
            "ions with one plus charge each float in the water. The right box is empty and carries a question mark.")
def particles(c):
    for x0, name in ((0, "before"), (6.4, "after")):
        c.path([(x0, 0), (x0 + 4.6, 0), (x0 + 4.6, 3.5), (x0, 3.5)], closed=True, width=0.9,
               fill=tint(BLUE, 0.96) if x0 == 0 else "white", layer=BACK)
        c.text((x0 + 2.3, -0.4), name)
    for p in WIRE:
        el.atom(c, p, "Cu", r=0.33)
    for p in IONS:
        el.atom(c, p, "Ag", r=0.38, charge=1)
    c.text((8.7, 1.75), "?")
    c.arrow((4.9, 1.75), (6.1, 1.75), width=1.1)
