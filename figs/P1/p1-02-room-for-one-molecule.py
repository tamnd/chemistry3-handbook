"""P1, Chapter 2, fig:mol-room-for-one-molecule. The room of one nitrogen molecule in the liquid and in the gas, to scale."""

import math

from _p1_02 import GAS, MARK, NA, tint

from chb.figlib import WIDE, figure
from chb.figlib import elements as el

BOND, REACH = 0.1098, 0.155                            # nm: the bond of N2 (NIST WebBook), and the radius for a drawn atom
WIDE_CUBE = (GAS["N2"] * 1e24 / NA) ** (1 / 3)         # nm, 1 L is 1e24 cubic nanometres
TIGHT = (35.0 * 1e21 / NA) ** (1 / 3)                  # one mole of the liquid takes 35 mL
assert round(WIDE_CUBE, 1) == 3.5 and round(TIGHT, 2) == 0.39 and round(WIDE_CUBE / TIGHT) == 9
assert 700 < (WIDE_CUBE / TIGHT) ** 3 < 730


def cube(c, x, y, a, turn=0.32, up=0.2):
    """A glass cube with the edge a, and the point in its middle."""
    dx, dy = turn * a, up * a
    for p, q in (((0, 0), (dx, dy)), ((dx, dy), (a + dx, dy)), ((dx, dy), (dx, a + dy))):
        c.segment((x + p[0], y + p[1]), (x + q[0], y + q[1]), color="muted", width=0.6, dash="dashed")
    c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill="none", color=MARK, width=1.0)
    c.path([(x, y + a), (x + dx, y + a + dy), (x + a + dx, y + a + dy), (x + a, y + a)], color=MARK, width=1.0)
    c.path([(x + a + dx, y + a + dy), (x + a + dx, y + dy), (x + a, y)], color=MARK, width=1.0)
    return x + (a + dx) / 2, y + (a + dy) / 2


def nitrogen(c, x, y, turn):
    dx, dy = (0.5 * BOND * t for t in (math.cos(turn), math.sin(turn)))
    for s in (-1, 1):
        el.atom(c, (x + s * dx, y + s * dy), "N", r=REACH, show="none")


@figure("p1-02-room-for-one-molecule", size=(WIDE, 2.7), kind="drawing",
        alt="Two cubes drawn to one scale, each with one molecule of nitrogen. In the liquid the cube has an edge of 0.39 nm, "
            "and the molecule fills it nearly. In the gas the edge is 3.5 nm, and the same molecule is a small speck in the "
            "middle.")
def room_for_one_molecule(c):
    x, y = cube(c, 0, 0, TIGHT)
    nitrogen(c, x, y, 0.5)
    c.text((TIGHT * 0.66, -0.08), "liquid", pos="below", gap=2)
    c.text((TIGHT * 0.66, -0.42), "0.39 nm", pos="below", gap=2, size="footnotesize")
    x, y = cube(c, 1.7, 0, WIDE_CUBE)
    nitrogen(c, x, y, 0.5)
    c.text((1.7 + WIDE_CUBE / 2, -0.08), "gas at 25 °C and 1 bar", pos="below", gap=2)
    c.text((1.7 + WIDE_CUBE / 2, -0.42), "3.5 nm", pos="below", gap=2, size="footnotesize")
