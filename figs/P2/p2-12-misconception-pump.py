"""P2, Chapter 12, fig:cor-misconception-pump. Two drawings of one plating cell: the source as a spring, and as a pump."""

from _p2_12_push import SILVER, moving, plate, source, tank

from chb.figlib import FULL, figure, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

SENT = {"A": (0, 2), "B": (2, 2)}                                            # electrons drawn in the left and the right wire
assert SENT["B"][0] == SENT["B"][1] and SENT["A"][0] != SENT["A"][1]


def cell(c, x, name):
    """The sheet at the left, the spoon at the right, and a source that takes back what the left wire brings."""
    left, right = SENT[name]
    tank(c, x, 0, 5.6, 2.5)
    plate(c, x + 0.7, 0.4, x + 1.1, 3.2, SILVER)
    ph.ellipse(c, (x + 4.6, 0.95), 0.4, 0.6, width=2.4, color=SILVER, fill=tint("#8A7A52", 0.35))
    c.path([(x + 4.53, 1.55), (x + 4.67, 1.55), (x + 4.7, 3.2), (x + 4.5, 3.2)], closed=True, width=0.6,
           fill=tint("#8A7A52", 0.35))
    ph.wire(c, [(x + 0.9, 3.2), (x + 0.9, 4.3), (x + 2.25, 4.3)])
    ph.wire(c, [(x + 4.6, 3.2), (x + 4.6, 4.3), (x + 3.25, 4.3)])
    source(c, x + 2.75, 4.3, 0.5, flip=True)
    if left:
        moving(c, x + 1.0, x + 2.05, 4.3, n=left, side=-1)
        el.atom(c, (x + 2.0, 0.95), "Ag", r=0.36, charge=1)
        c.arrow((x + 1.15, 0.95), (x + 1.58, 0.95), width=1.0)
    moving(c, x + 3.45, x + 4.5, 4.3, n=right, side=-1)
    el.atom(c, (x + 3.2, 0.95), "Ag", r=0.36, charge=1)
    c.arrow((x + 3.65, 0.95), (x + 4.1, 0.95), width=1.0)
    c.text((x + 0.1, 4.95), name)
    c.text((x + 0.9, -0.4), "sheet")
    c.text((x + 4.6, -0.4), "spoon")


@figure("p2-12-misconception-pump", size=(FULL, 2.55), kind="apparatus",
        alt="Two drawings of the same cell with a sheet of silver at the plus side of a source and a spoon at the minus "
            "side. In both, electrons go through the right wire to the spoon, and a silver ion goes to the spoon. In drawing "
            "A nothing moves in the left wire and nothing leaves the sheet. In drawing B as many electrons go from the "
            "sheet to the source, and a silver ion leaves the sheet.")
def pump(c):
    cell(c, 0, "A")
    cell(c, 8.4, "B")
