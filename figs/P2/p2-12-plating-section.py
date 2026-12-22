"""P2, Chapter 12, fig:cor-plating-section. Silver goes from a sheet to a spoon, and the liquid keeps its silver."""

from _p2_12_push import SILVER, moving, plate, source, tank

from chb.figlib import WIDE, figure, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph


@figure("p2-12-plating-section", size=(WIDE, 2.8), kind="apparatus",
        alt="A beaker with a liquid that has silver ions in it. At the left hangs a sheet of silver, joined to the plus side "
            "of a battery, and a silver ion leaves it. At the right hangs a spoon, joined to the minus side, and a silver "
            "ion comes to it. Electrons go in the wire from the sheet through the battery to the spoon.")
def plating(c):
    tank(c, 0, 0, 7.0, 3.1)
    plate(c, 0.8, 0.5, 1.25, 4.0, SILVER)
    ph.wire(c, [(1.02, 4.0), (1.02, 5.0), (3.0, 5.0)])
    n = 40
    import math
    bowl = [(5.75 + 0.48 * math.sin(2 * math.pi * i / n), 1.05 + 0.75 * math.cos(2 * math.pi * i / n)) for i in range(n)]
    c.path(bowl, closed=True, width=2.6, color=SILVER, fill=tint("#8A7A52", 0.35))
    c.path([(5.67, 1.8), (5.83, 1.8), (5.87, 4.0), (5.63, 4.0)], closed=True, width=0.6, fill=tint("#8A7A52", 0.35))
    ph.wire(c, [(5.75, 4.0), (5.75, 5.0), (4.0, 5.0)])
    source(c, 3.5, 5.0, 0.5, flip=True)
    moving(c, 1.2, 2.7, 5.0)
    moving(c, 4.3, 5.6, 5.0)
    el.atom(c, (2.25, 1.6), "Ag", r=0.38, charge=1)
    c.arrow((1.35, 1.6), (1.8, 1.6), width=1.0)
    el.atom(c, (4.15, 1.2), "Ag", r=0.38, charge=1)
    c.arrow((4.6, 1.2), (5.1, 1.2), width=1.0)
    c.text((-0.3, 1.6), "sheet of silver", pos="left", gap=0)
    c.text((7.3, 1.05), "spoon", pos="right", gap=0)
    c.text((0.75, 5.0), "anode", pos="left", gap=0)
    c.text((6.05, 5.0), "cathode", pos="right", gap=0)
