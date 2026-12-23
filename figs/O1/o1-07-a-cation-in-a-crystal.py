"""O1, Chapter 7, fig:hil-a-cation-in-a-crystal. The tert-butyl cation with its measured lengths and angles, beside its large partner."""

import math

from _o1_07 import page

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
LENGTHS, ANGLES = (1.429, 1.438, 1.459), (120.3, 120.0, 119.7)      # kato2004
assert abs(sum(ANGLES) - 360) < 0.05


@figure("o1-07-a-cation-in-a-crystal", size=(FULL, 2.6), kind="drawing",
        alt="Four carbon atoms in one plane, one in the middle and three around it. The bonds are 1.429, 1.438 and 1.459, the angles 120.3, 120.0 and 119.7 degrees. "
            "Beside them a large ball, the partner with the charge minus one.")
def cation(c):
    page(c, FULL, 2.6)
    m, long = (4.2, 2.75), 1.42                                       # cm for each unit of 10^-10 m
    turn = [90.0, 90.0 - ANGLES[0], 90.0 + ANGLES[2]]
    assert abs((turn[2] - turn[1]) % 360 - (360 - ANGLES[1])) < 0.05
    for a, d in zip(turn, LENGTHS, strict=True):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        p = (m[0] + long * d * u[0], m[1] + long * d * u[1])
        c.segment(m, p, color="#6B7280", width=3.0, layer=BACK)
        ph.ball(c, p, 0.42, color="ink", fill="#4B5563", k=0.45)
        c.label(p, r"\mathrm{CH_3}", pos="right" if u[0] > -0.1 else "left", gap=15)
        n = (-u[1], u[0]) if a == 90.0 or u[0] > 0 else (u[1], -u[0])
        n = (0.30, 0) if a == 90.0 else (0, 0.30)
        c.text((m[0] + 0.55 * long * d * u[0] + n[0], m[1] + 0.55 * long * d * u[1] + n[1]), f"{d:.3f}",
               pos="right" if a == 90.0 else ("above right" if u[0] > 0 else "above left"), gap=0)
    ph.ball(c, m, 0.42, color="ink", fill="#4B5563", k=0.45)
    c.label((m[0] + 0.36, m[1] + 0.36), "+", pos="above right", gap=0)
    for a, t in ((turn[0] - ANGLES[0] / 2, ANGLES[0]), (turn[1] - ANGLES[1] / 2, ANGLES[1]), (turn[0] + ANGLES[2] / 2, ANGLES[2])):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        r = 1.0 if u[1] < -0.5 else 2.05
        if u[1] < -0.5:
            c.text((m[0], m[1] - r), f"{t:.1f}°", pos="center", color="#1D4ED8")
        else:
            c.text((m[0] + r * u[0], m[1] + r * u[1] + 0.3), f"{t:.1f}°", pos="center", color="#1D4ED8")
    ph.ball(c, (10.9, 2.75), 1.9, color="ink", fill="#A7B0A0", k=0.35)
    c.label((10.9, 2.95), "-", pos="center", size="Large")
    c.text((10.9, 0.45), "the large partner", pos="center")
    c.text((4.2, 0.45), "four carbon atoms in one plane", pos="center")
