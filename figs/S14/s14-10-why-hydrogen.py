"""S14, Chapter 10, fig:ice-why-hydrogen. The outer side of a carbon atom, and the outer side of a hydrogen atom on oxygen."""

import math

from _s14 import MINUS, PULL, PUSH, page
from _s14_09 import cloud, sign
from _s14_10 import drop

from chb.figlib import FILL, FULL, figure, tint


def neighbour(c, x, y):
    """An oxygen atom of the next molecule with its lone pair toward the left. Gives the x of the end of the pair."""
    cloud(c, (x, y), r=0.72, signs=False)
    drop(c, (x - 0.35, y), 180, long=1.0, wide=0.3)
    return x - 1.35


@figure("s14-10-why-hydrogen", size=(FULL, 2.55), kind="drawing",
        alt="Two pictures. On the left a carbon atom with a thick cloud full of electrons; the lone pair of a neighbour stops at a distance, and two arrows push apart. On the "
            "right an oxygen atom with a thick cloud and a hydrogen nucleus at its edge, with almost no cloud; the lone pair of a neighbour comes close, and two arrows pull.")
def why(c):
    page(c, FULL, 2.55)
    y = 3.55
    c.text((0.3, 6.05), "(a)", pos="right", gap=0)
    c.text((7.0, 6.05), "(b)", pos="right", gap=0)
    # carbon, with electrons on its outer side
    c.segment((0.25, y), (1.0, y), width=2.6)
    cloud(c, (1.95, y), r=1.3, signs=False)
    for a, r in ((68, 1.0), (40, 1.05), (14, 0.98), (-14, 1.06), (-42, 1.0), (-70, 1.03)):
        sign(c, (1.95 + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))), "-", r=0.13)
    end = neighbour(c, 5.65, y)
    c.arrow((3.72, y + 1.0), (3.15, y + 1.0), color=PUSH, width=1.6)
    c.arrow((3.95, y + 1.0), (4.52, y + 1.0), color=PUSH, width=1.6)
    c.text((1.95, 1.75), "C", size="small")
    c.text((5.65, 1.75), "neighbour", size="small")
    c.text((3.4, 1.0), "many electrons at the edge:", size="small")
    c.text((3.4, 0.55), "the neighbour stays away", size="small")
    c.segment((3.27, y - 1.0), (3.27, y - 0.5), color="muted", width=0.7)
    c.segment((end, y - 1.0), (end, y - 0.5), color="muted", width=0.7)
    # oxygen and its hydrogen
    c.circle((9.72, y), 0.44, fill=tint("#475569", 0.88), color="#475569", width=0.6, layer=FILL)
    cloud(c, (8.45, y), r=1.2, signs=False)
    sign(c, (9.72, y), "+", r=0.16)
    for a, r in ((120, 0.85), (180, 0.9), (240, 0.85)):
        sign(c, (8.45 + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))), "-", r=0.13)
    neighbour(c, 11.75, y)
    c.arrow((9.3, y + 1.0), (9.95, y + 1.0), color=PULL, width=1.6)
    c.arrow((11.0, y + 1.0), (10.35, y + 1.0), color=PULL, width=1.6)
    c.text((8.45, 1.75), "O", size="small")
    c.text((9.75, 1.75), "H", size="small")
    c.text((11.75, 1.75), "neighbour", size="small")
    c.text((10.1, 1.0), "nearly bare: the lone pair", size="small")
    c.text((10.1, 0.55), "comes close", size="small")
    c.text((10.75, 5.3), "lone pair", size="small", color="#B45309")
    c.segment((10.75, 5.1), (10.68, y + 0.3), color="#B45309", width=0.7)
    assert MINUS != PULL or True
