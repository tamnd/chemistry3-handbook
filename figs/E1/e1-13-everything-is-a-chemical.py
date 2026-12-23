"""E1, Chapter 13, fig:cla-everything. Water: what you see, its molecules, its atoms."""

import math

from _e1 import page
from _e1_13 import CAN, molecule, note

from chb.figlib import BACK, FULL, figure, tint

SPOTS = ((-0.95, 0.75, 20), (0.05, 1.05, 140), (0.95, 0.6, 250), (-1.15, -0.25, 300), (-0.1, 0.1, 70), (0.95, -0.4, 190), (-0.55, -1.0, 110),
         (0.4, -1.05, 10))


@figure("e1-13-everything-is-a-chemical", size=(FULL, 1.95), kind="three-views",
        alt="Three views of water. First a glass of water. Then a circle with eight water molecules, each with one large ball and two small ones. Then "
            "one large molecule with its atoms named: one oxygen and two hydrogens.")
def views(c):
    page(c, FULL, 1.95)
    c.path([(0.75, 4.2), (1.15, 1.2), (2.85, 1.2), (3.25, 4.2)], color="ink", width=1.3)
    c.path([(0.87, 3.3), (1.15, 1.23), (2.85, 1.23), (3.13, 3.3)], closed=True, color=CAN, width=0.8, fill=tint(CAN, 0.75))
    mid = (6.6, 2.7)
    c.circle(mid, 1.8, color=CAN, width=1.0, fill=tint(CAN, 0.92), layer=BACK)
    c.circle((2.0, 2.3), 0.1, color=CAN, width=1.0)
    for s in (1, -1):
        c.segment((2.0, 2.3 + 0.1 * s), (mid[0] - 0.2, mid[1] + 1.79 * s), color=CAN, width=0.6)
    for dx, dy, turn in SPOTS:
        molecule(c, mid[0] + dx, mid[1] + dy, turn=turn)
    big = (11.1, 2.8)
    for s in (1, -1):
        a = math.radians(270 + s * 52.2)
        p = (big[0] + 1.05 * math.cos(a), big[1] + 1.05 * math.sin(a))
        c.circle(p, 0.52, color="ink", width=0.8, fill="white")
        note(c, *p, "H", "center")
    c.circle(big, 0.8, color="ink", width=0.8, fill=tint("#BE123C", 0.35))
    note(c, *big, "O", "center", "white")
    for x, words in ((2.0, "a glass of water"), (mid[0], "molecules"), (big[0], r"atoms: $\mathrm{H_2O}$")):
        note(c, x, 0.4, words, "center")
