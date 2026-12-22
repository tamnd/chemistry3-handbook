"""P1, Chapter 2, fig:mol-molar-volume-cube. One mole of a gas as a cube, one mole of liquid nitrogen, and a football."""

import math

from _p1_02 import GAS_MASS, LIQUID_N2, MARK, VM

from chb.figlib import WIDE, figure, tint

S = 0.115                                         # centimetres of the page for one real centimetre
EDGE, SMALL = (1000 * VM) ** (1 / 3), (GAS_MASS["N2"] / LIQUID_N2) ** (1 / 3)
BALL = 69 / math.pi                               # cm, for a circumference of 68 to 70 cm
assert round(EDGE, 1) == 29.2 and round(SMALL, 1) == 3.3 and round(BALL) == 22
assert round(GAS_MASS["N2"] / LIQUID_N2) == 35


def cube(c, x, a, fill, dash="solid"):
    d = 0.3 * a
    c.polygon([(x, 0), (x + a, 0), (x + a, a), (x, a)], fill=fill, width=0.9)
    c.polygon([(x, a), (x + a, a), (x + a + d, a + d), (x + d, a + d)], fill=fill, width=0.9)
    c.polygon([(x + a, 0), (x + a + d, d), (x + a + d, a + d), (x + a, a)], fill=fill, width=0.9)


@figure("p1-02-molar-volume-cube", size=(WIDE, 2.35), kind="drawing",
        alt="A large cube with an edge of 29.2 cm, for one mole of a gas. Beside it a small cube with an edge of 3.3 cm, "
            "for one mole of liquid nitrogen, and a football with a diameter of 22 cm.")
def molar_volume(c):
    c.fixed = 1.0
    a, s, r = S * EDGE, S * SMALL, S * BALL / 2
    cube(c, 0, a, tint(MARK, 0.88))
    c.text((a / 2, a / 2 + 0.22), "one mole of a gas")
    c.text((a / 2, a / 2 - 0.25), f"{VM} L")
    c.text((a / 2, -0.32), f"{EDGE:.1f} cm")
    x = a * 1.3 + 0.95
    cube(c, x, s, tint(MARK, 0.4))
    c.text((x + s / 2 + 0.05, s + 0.85), "one mole,")
    c.text((x + s / 2 + 0.05, s + 0.42), "liquid")
    c.text((x + s / 2, -0.32), f"{SMALL:.1f} cm")
    q = (x + s + 1.0 + r, r)
    c.circle(q, r, fill="white", width=0.9)
    five = [(q[0] + 0.36 * r * math.sin(2 * math.pi * k / 5), q[1] + 0.36 * r * math.cos(2 * math.pi * k / 5)) for k in range(5)]
    # each corner of the dark patch in the middle is joined by a seam to a corner of another dark patch
    c.polygon(five, fill=tint("ink", 0.35), width=0.7)
    for k in range(5):
        t = 2 * math.pi * k / 5
        joint = (q[0] + 0.72 * r * math.sin(t), q[1] + 0.72 * r * math.cos(t))
        c.segment(five[k], joint, width=0.7)
        rim = []
        for side in (-1, 1):
            u = t + side * 0.36
            edge = (q[0] + 0.9 * r * math.sin(u), q[1] + 0.9 * r * math.cos(u))
            rim.append((u, edge))
        c.polygon([rim[0][1]] + [(q[0] + r * math.sin(rim[0][0] + (rim[1][0] - rim[0][0]) * j / 8),
                                  q[1] + r * math.cos(rim[0][0] + (rim[1][0] - rim[0][0]) * j / 8)) for j in range(9)]
                  + [rim[1][1], joint], fill=tint("ink", 0.35), width=0.7)
    c.text((q[0], -0.32), f"football, {BALL:.0f} cm")
