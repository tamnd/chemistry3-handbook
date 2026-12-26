"""T1, Chapter 3, Section 1. Water molecules leave the crust and fly among the molecules of the air."""

import math

from _t1 import WATER, page, words
from _t1_03 import DRY

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.75


@figure("t1-03-water-goes-into-the-air", size=(FULL, H), kind="particles",
        alt="Below, a piece of bread with long winding brown chains and water molecules between them. Above the crust is air with molecules of nitrogen and oxygen, and among them eight molecules of water. Three arrows show water molecules that leave the crust, and one shows a molecule that comes back.")
def way(c):
    page(c, FULL, H)
    c.path([(0.2, 0.95), (13.25, 0.95), (13.25, 2.7), (0.2, 2.7)], closed=True, color=None, fill="#EFE5D0", layer=0)
    c.path([(0.2 + 13.05 * k / 80, 2.7 + 0.05 * math.sin(0.9 * k)) for k in range(81)], color=DRY, width=2.4)
    for j, y in enumerate((1.25, 1.95)):
        c.path([(0.3 + 12.8 * k / 160, y + 0.13 * math.sin(0.42 * k + 1.7 * j)) for k in range(161)], color=DRY, width=2.0)
    for x, y, a in ((0.9, 1.6, 10), (2.6, 2.3, 100), (4.3, 1.58, 200), (6.1, 2.35, 40), (7.9, 1.6, 300), (9.6, 2.3, 150), (11.3, 1.6, 80), (12.6, 2.3, 220)):
        pt.molecule(c, (x, y), "H2O", r=0.17, turn=a)
    air = pt.Vessel((0.35, 3.4, 13.1, 6.9))
    pt.fill(c, air, {"N2": 14, "O2": 4, "H2O": 8}, r=0.17, seed=4, gap=0.12)
    for x, up in ((2.0, 1), (5.2, 1), (8.7, 1), (11.9, 0)):
        c.arrow((x, 2.85 if up else 3.6), (x, 3.6 if up else 2.85), color=WATER, width=1.6)
    pt.key(c, (0.7, 0.45), {"H2O": 1, "N2": 1, "O2": 1}, r=0.18, step=2.3, words={"H2O": "water", "N2": "nitrogen", "O2": "oxygen"})
    words(c, 9.1, 0.45, "brown: starch and protein")
    pt.not_to_scale(c, (12.4, 0.45))
