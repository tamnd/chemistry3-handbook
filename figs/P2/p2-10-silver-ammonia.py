"""P2, Chapter 10, fig:sto-silver-ammonia. Two ammonia molecules hold a silver ion from the crystal."""

import math

from _p2_10 import CLEAR, block, disc

from chb.figlib import BACK, FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

COLOURS = "real"
LOST = ((3, 1), (3, 2))
assert ch.conserved({"AgCl": 1, "NH3": 2}, {"Ag(NH3)2+": 1, "Cl-": 1})


def ammonia(c, p, turn, pair=True):
    """A molecule of ammonia. Its lone pair points in the direction `turn`."""
    a = math.radians(turn)
    for d in (130, 180, 230):
        b = a + math.radians(d)
        c.circle((p[0] + 0.55 * math.cos(b), p[1] + 0.55 * math.sin(b)), 0.24, color="ink", width=0.5, fill="white")
    c.circle(p, 0.46, color="ink", width=0.5, fill=el.colour("N"))
    if pair:
        for d in (-0.16, 0.16):
            c.circle((p[0] + 0.68 * math.cos(a) - d * math.sin(a), p[1] + 0.68 * math.sin(a) + d * math.cos(a)), 0.075, color=None, fill="ink")


@figure("p2-10-silver-ammonia", size=(FULL, 2.6), kind="particles",
        alt="Left a crystal of silver and chloride ions in water. One silver ion has left it. In the middle it stands between "
            "two ammonia molecules whose lone pairs point at it. Right the three are together in a straight line, a plus "
            "ion. A chloride ion swims free below.")
def silver_ammonia(c):
    c.path([(0, 0), (26, 0), (26, 7.2), (0, 7.2)], closed=True, color=None, fill=CLEAR, layer=BACK)
    block(c, 0.75, 0.75, 4, 6, pair=("Ag+", "Cl-"), skip=LOST)
    y = 4.4
    c.arrow((4.6, 2.6), (8.1, y - 0.5), width=1.0)
    ammonia(c, (6.6, y + 0.4), 0)
    disc(c, (9.0, y), "Ag+")
    ammonia(c, (11.4, y - 0.4), 180)
    c.text((6.5, y + 1.5), "ammonia")
    c.text((11.5, y + 1.0), "ammonia")
    c.arrow((13.0, y), (15.6, y), width=1.2)
    ammonia(c, (18.0, y), 0, pair=False)
    ammonia(c, (20.4, y), 180, pair=False)
    disc(c, (19.2, y), "Ag+", scale=1.35)
    c.label((19.2, y - 1.4), ch.tex("Ag(NH3)2+"), pos="center")
    disc(c, (8.2, 1.2), "Cl-")
    c.text((9.1, 1.2), "chloride stays free", pos="right", gap=0)
    c.text((19.2, y + 1.3), "it cannot settle")
