"""P1, Chapter 14, fig:sti-ion-in-water. A sodium ion and a chloride ion, each with molecules of water around it."""

import random

from _p1_14b import at, bond, fill, water

from chb.figlib import FULL, elements, figure
from chb.figlib import chem as ch

COLOURS = "real"
WIDE, HIGH, R = 5.7, 3.7, 0.42                           # half of the box, and the radius of an oxygen atom
#      ion   sign  radius  molecules  distance  first angle
IONS = (("Na", "+", 0.42, 4, 1.45, 45), ("Cl", "−", 0.76, 6, 1.95, 0))


@figure("p1-14-ion-in-water", size=(FULL, 2.5), panels=2, kind="particles",
        alt="Two boxes of water molecules. In the middle of the left one is a small plus ion, and the four molecules next to it "
            "turn their oxygen to it. In the middle of the right one is a large minus ion, and the six molecules next to it "
            "each turn one hydrogen to it. The molecules farther out point in all directions.")
def ion_in_water(*panels):
    for c, (symbol, sign, r, n, far, first), seed in zip(panels, IONS, (4, 9), strict=True):
        rnd = random.Random(seed)
        places = [(first + 360 * k / n, at((0, 0), first + 360 * k / n, far)) for k in range(n)]
        fixed = [(0, 0, far + 1.15)]
        for p in fill((-WIDE + 0.75, -HIGH + 0.75, WIDE - 0.75, HIGH - 0.75), 1.16, seed, fixed, 1.2):
            water(c, p, 360 * rnd.random(), R)
        for angle, p in places:
            water(c, p, angle if sign == "+" else angle + 180 + 52, R)
            bond(c, (0, 0), p, r, R if sign == "+" else 1.6 * R)
        elements.atom(c, (0, 0), symbol, r=r, show="none")
        c.text((0, 0), sign, pos="center", halo=False)
        ch.box(c, -WIDE, -HIGH, WIDE, HIGH)
    panels[0].caption, panels[1].caption = "a sodium ion", "a chloride ion"
