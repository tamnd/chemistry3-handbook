"""P2, Chapter 2, fig:sol-water-around-ions. Water turns its oxygen to a sodium ion and a hydrogen to a chloride ion.

The distances are the first peaks of mancinelli2007, Table 4: Na to O 2.34, Cl to O 3.16, Cl to H 2.19 angstroms.
"""

import math

from chb.figlib import FULL, figure
from chb.figlib import elements as el

NA_O, CL_O, CL_H = 2.34, 3.16, 2.19
OH, HOH = 0.97, 104.5
assert CL_H + OH == 3.16                               # so the bridge Cl, H, O is nearly straight


def at(p, r, degrees):
    a = math.radians(degrees)
    return p[0] + r * math.cos(a), p[1] + r * math.sin(a)


@figure("p2-02-water-around-ions", size=(FULL, 2.6), panels=2, kind="particles",
        alt="Left: a sodium ion with four water molecules around it. Each turns its red oxygen atom to the ion, 2.34 "
            "angstroms away. Right: a chloride ion with four water molecules. Each points one hydrogen atom to the ion, "
            "and its oxygen atom is 3.16 angstroms away.")
def water_around_ions(a, b):
    for c in (a, b):
        c.view(-5.1, 5.1, -5.3, 4.9)
    for k in range(4):
        d = 45 + 90 * k
        o = at((0, 0), NA_O, d)
        for s in (-1, 1):
            el.atom(a, at(o, OH, d + s * HOH / 2), "H", r=0.42, show="none")
        el.atom(a, o, "O", r=0.62)
        o = at((0, 0), CL_O, d)
        el.atom(b, at(o, OH, d + 180), "H", r=0.42, show="none")
        el.atom(b, at(o, OH, d + 180 + (HOH if k % 2 else -HOH)), "H", r=0.42, show="none")
        el.atom(b, o, "O", r=0.62)
    el.atom(a, (0, 0), "Na", r=0.95, charge=1, size="small")
    el.atom(b, (0, 0), "Cl", r=1.35, charge=-1, size="small")
    for c, long, words in ((a, NA_O, "2.34 Å"), (b, CL_O, "3.16 Å")):
        y = -4.2
        c.path([(0, y), (long, y)], arrow="<->", width=0.8)
        c.text((long / 2, y - 0.55), words)
    a.text((0, 4.4), "oxygen turned to the ion")
    b.text((0, 4.4), "hydrogen turned to the ion")
