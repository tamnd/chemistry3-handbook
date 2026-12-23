"""S15, Chapter 2, fig:doz-ball-into-boxes. The volume of the ball, divided by the volume of one cube, times 8."""

import math

from _s15 import BUILDS, MARK, page
from _s15_02 import N_A, cube, sci

from chb.figlib import FULL, figure, tint

BALL, EDGE, M = math.pi / 6 * 9.36 ** 3, 5.431e-8, 28.09   # cm3, cm, g/mol; the ball with the rounded width of the text
CELL = EDGE ** 3
ATOMS = 429.4 / CELL * 8
assert round(BALL, 1) == 429.4 and round(CELL / 1e-22, 3) == 1.602 and round(ATOMS / 1e25, 3) == 2.144
assert round(ATOMS / (1000 / M) / 1e23, 2) == 6.02 and abs(ATOMS / (1000 / M) / N_A - 1) < 1e-3


@figure("s15-02-ball-into-boxes", size=(FULL, 1.8), kind="drawing",
        alt="A sum in pictures. A ball with 429.4 cubic centimetres, divided by a small cube with 1.602 times ten to the minus 22 cubic centimetres, times 8 atoms in each cube, "
            "is 2.144 times ten to the 25 atoms.")
def boxes(c):
    page(c, FULL, 1.8)
    y = 2.9
    c.circle((1.75, y), 1.25, width=0.9, fill=tint("#64748B", 0.72))
    c.arrow((1.75, y), (0.52, y), width=0.7)
    c.arrow((1.75, y), (2.98, y), width=0.7)
    c.text((1.75, y + 0.3), "9.36 cm", pos="center")
    cube(c, 4.9, y - 0.65, 1.0, MARK, front=0.8)
    for k in range(8):
        c.circle((8.15 + 0.42 * (k % 4), y - 0.2 + 0.45 * (k // 4)), 0.16, width=0.6, fill=tint(BUILDS, 0.5))
    c.label((3.85, y), r"\div", pos="center", size="Large")
    c.label((7.2, y), r"\times", pos="center", size="Large")
    c.label((10.2, y), "=", pos="center", size="Large")
    c.label((11.9, y), sci(2.144e25, 4), pos="center")
    for x, t in ((1.75, r"429.4\ \mathrm{cm^3}"), (5.4, sci(CELL, 4) + r"\ \mathrm{cm^3}"), (8.8, r"8\ \text{atoms}"), (11.9, r"\text{atoms}")):
        c.label((x, 0.95), t, pos="center")
    for x, t in ((1.75, "the ball"), (5.4, "one cube"), (8.8, "in each cube"), (11.9, "in the ball")):
        c.text((x, 0.35), r"\strut " + t, pos="center", color="mutedtext")
