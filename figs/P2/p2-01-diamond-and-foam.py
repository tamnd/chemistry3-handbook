"""P2, Chapter 1, fig:eqp-diamond-and-foam. A glass and a ring, each at two moments, with the equation of each."""

import math

from _p2_01 import CO2, MARK, tumbler

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them

ch.conserved({"NaHCO3": 3, "C6H8O7": 1}, {"CO2": 3, "H2O": 3, "Na3C6H5O7": 1})
ch.conserved({"C": 1, "O2": 1}, {"CO2": 1})
ALT = ("Four pictures in two pairs. A glass that foams, and two minutes later the same glass, clear and calm. A ring "
       "with a diamond, and a hundred years later the same ring with the same diamond.")


def ring(c, x, y, r=0.72):
    """A ring that stands on the table, its stone on top."""
    c.circle((x, y + r), r, width=1.0)
    c.circle((x, y + r), r - 0.12, width=0.7)
    s, z = 0.42, y + 2 * r + 0.44                       # half of the width of the stone, and the height of its girdle
    c.path([(x - 0.3, y + 2 * r - 0.05), (x - s, z)], width=0.9)
    c.path([(x + 0.3, y + 2 * r - 0.05), (x + s, z)], width=0.9)
    top = [(x - s, z), (x - 0.24, z + 0.2), (x + 0.24, z + 0.2), (x + s, z)]
    c.path([*top, (x, z - 0.46)], closed=True, width=0.9, color=CO2, fill=tint(CO2, 0.88))
    c.segment((x - s, z), (x + s, z), width=0.6, color=CO2)
    for u in (-0.16, 0.16):
        c.segment((x + u, z), (x, z - 0.46), width=0.5, color=CO2)
        c.path([(x + 1.5 * u, z + 0.2), (x + u, z), (x, z + 0.2)], width=0.5, color=CO2)
    for a in (50, 90, 130):
        q = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((x + 0.5 * q[0], z + 0.1 + 0.36 * q[1]), (x + 0.72 * q[0], z + 0.1 + 0.58 * q[1]), width=0.6, color="muted")


@figure("p2-01-diamond-and-foam", size=(FULL, 2.45), alt=ALT, kind="story")
def diamond_and_foam(c):
    c.segment((0, 0), (6.3, 0), color="muted", width=0.9, layer=BACK)
    c.segment((7.1, 0), (13.4, 0), color="muted", width=0.9, layer=BACK)
    tumbler(c, 1.4, 0, foam=0.42, bubbles=26, level=0.45, seed=3)
    tumbler(c, 4.9, 0, level=0.46)
    ring(c, 8.5, 0)
    ring(c, 12.0, 0)
    for x, a, b in ((1.4, 4.9, "2 minutes"), (8.5, 12.0, "100 years")):
        c.arrow((x + 1.2, 1.15), (a - 1.2, 1.15), color=MARK, width=1.2)
        c.text(((x + a) / 2, 1.5), b, color=MARK)
    c.label((3.15, -0.55), r"\mathrm{3\,NaHCO_3 + C_6H_8O_7 \rightarrow}", pos="center")
    c.label((3.15, -1.05), r"\mathrm{3\,CO_2 + 3\,H_2O + Na_3C_6H_5O_7}", pos="center")
    c.label((10.25, -0.55), r"\mathrm{C + O_2 \rightarrow CO_2}", pos="center")
