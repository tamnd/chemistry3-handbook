"""P5, Chapter 6, fig:nmd-water-springs. The springs of the bonds, between the bonds, and of the angle."""

import math

from _p5 import SHAKE, TURN, page, says
from _p5_06 import ANGLE, BOND, WATER, atom, spring, water_places

from chb.figlib import figure

ANGLE_SPRING = WATER[2] * (BOND * 1e-12) ** 2 * 1e18
assert round(ANGLE_SPRING, 3) == 0.645 and round(WATER[0]) == 767 and round(WATER[1]) == -9


@figure("p5-06-three-springs-of-water", size=(5.3, 2.05), kind="drawing",
        alt="A large molecule of water. Each bond is drawn as a coil with the number 767 newtons per metre. An arc between the bonds is marked with the spring of the angle, 0.645 attojoule for a radian squared. A dashed line from bond to bond is marked with minus 9 newtons per metre.")
def springs(c):
    page(c, 5.3, 2.05)
    size = 3.2
    spots = [(6.73 + size / BOND * a, 4.4 + size / BOND * b) for a, b in water_places()]
    for p in spots[1:]:
        spring(c, spots[0], p, turns=9, height=0.16, width=1.4, colour=SHAKE, lead=0.45)
    half = math.radians(ANGLE / 2)
    arc = [(6.73 + 1.25 * math.sin(half * k / 20), 4.4 - 1.25 * math.cos(half * k / 20)) for k in range(-17, 18)]
    c.path(arc, color=TURN, width=1.6)
    c.text((6.73, 2.95), rf"$k_\theta = {ANGLE_SPRING:.3f}$ aJ/rad$^2$", color=TURN, pos="below", gap=2)
    low = [(6.73 + s * 2.05 * math.sin(half), 4.4 - 2.05 * math.cos(half)) for s in (-1, 1)]
    c.text((6.73, 1.72), "$k_{12} = -9$ N/m", size="small")
    c.segment((low[0][0] + 0.35, 2.05), (low[1][0] - 0.35, 2.05), dash="dashed", width=1.0)
    c.segment((low[0][0] + 0.35, 2.05), (low[0][0] + 0.05, 3.05), dash="dashed", width=1.0)
    c.segment((low[1][0] - 0.35, 2.05), (low[1][0] - 0.05, 3.05), dash="dashed", width=1.0)
    atom(c, *spots[0], "O", r=0.36)
    for s, p in ((-1, spots[1]), (1, spots[2])):
        atom(c, *p, "H", r=0.28)
        c.text((6.73 + s * 1.75, 3.85), "$k = 767$ N/m", pos="right" if s > 0 else "left", color=SHAKE, gap=2)
    says(c, 13.2, 0.3, "calculated from three measured lines")
