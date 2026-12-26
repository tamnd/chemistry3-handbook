"""P5, Chapter 7, fig:ram-long-and-short. Two electrons with two protons at three distances, and how soft the cloud is."""

import math

from _p5 import STRUT, atom, page
from _p5_07 import cloud

from chb.figlib import figure

HELIUM, HYDROGEN, ATOM = 0.21, 0.79, 0.667          # in cubic angstrom, cccbdbpolarizability2026
UNIT = 1.75                                          # square centimetres of the page for one cubic angstrom, over pi


@figure("p5-07-cloud-long-bond-short-bond", size=(5.3, 2.2), kind="drawing",
        alt="Three clouds with areas to scale. Left, a small round cloud around one nucleus, helium, 0.21. Middle, an oval cloud around two hydrogen atoms at the distance of the bond, 0.79. Right, two round clouds far apart, two hydrogen atoms, 1.33.")
def clouds(c):
    page(c, 5.3, 2.2)
    y = 3.1
    cloud(c, 1.9, y, math.sqrt(HELIUM * UNIT), math.sqrt(HELIUM * UNIT))
    atom(c, 1.9, y, "He", r=0.25)
    part = math.sqrt(HYDROGEN * UNIT / 1.25)
    cloud(c, 5.6, y, 1.25 * part, part)
    for s in (-1, 1):
        atom(c, 5.6 + 0.42 * s, y, "H")
    r = math.sqrt(ATOM * UNIT)
    for x in (9.4, 11.9):
        cloud(c, x, y, r, r)
        atom(c, x, y, "H")
    for x, name, number in ((1.9, "one nucleus", "0.21"), (5.6, "a bond", "0.79"), (10.65, "far apart", "1.33")):
        c.text((x, 5.0), STRUT + name)
        c.text((x, 1.25), STRUT + number)
    c.text((13.2, 0.65), STRUT + "softness of the cloud in \\AA$^3$, measured", pos="left", size="small", color="mutedtext", gap=0)
    c.arrow((0.5, 0.65), (7.0, 0.65), width=0.9)
    c.text((3.75, 0.6), STRUT + "longer, softer", pos="below", size="small", gap=0)
