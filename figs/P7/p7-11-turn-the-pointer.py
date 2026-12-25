"""P7, Chapter 11, fig:imp-turn-the-pointer. Two arrows that turn together, and their shadows."""

import math

from _p7 import page
from _p7_11 import CURRENT, POINT, STRUT, VOLTAGE

from chb.figlib import FULL, figure

PHI = -math.atan2(POINT.imag, POINT.real)
MOMENTS = (0.0, 1 / 8, 1 / 4)
assert round(math.degrees(PHI)) == 36


@figure("p7-11-turn-the-pointer", size=(FULL, 2.35), kind="map",
        alt="Three moments of one swing, an eighth of a turn apart. Each time two arrows start at the middle of a ring, a solid one for the voltage and a broken one for the current, "
            "and the current is 36 degrees ahead. Dotted lines go down from their tips to a level axis: the shadows are the two readings.")
def turn(c):
    page(c, FULL, 2.35)
    for k, t in enumerate(MOMENTS):
        x, y, r, q = 2.25 + 4.45 * k, 3.45, 1.6, 1.15
        c.circle((x, y), r, color="light", width=0.6)
        c.circle((x, y), q, color="light", width=0.6)
        c.arrow((x - 1.95, 1.35), (x + 2.0, 1.35), width=0.7)
        c.segment((x, 1.27), (x, 1.43), width=0.7)
        for length, angle, ink, dash in ((r, 2 * math.pi * t, VOLTAGE, "solid"), (q, 2 * math.pi * t + PHI, CURRENT, "dashed")):
            tip = (x + length * math.cos(angle), y + length * math.sin(angle))
            c.arrow((x, y), tip, color=ink, width=1.5, dash=dash)
            c.segment(tip, (tip[0], 1.35), color="muted", width=0.5, dash="dotted")
            c.circle((tip[0], 1.35), 0.07, color=ink, fill=ink if dash == "solid" else "white", width=0.9)
        a = 360 * t
        c.arc((x, y), 1.75, a, a + math.degrees(PHI), width=0.9)
        m = math.radians(a + math.degrees(PHI) / 2)
        c.text((x + 2.12 * math.cos(m), y + 2.08 * math.sin(m)), STRUT + "36°")
        c.text((x, 0.55), STRUT + ("at the start", "an eighth of a turn later", "a quarter of a turn later")[k])
    c.text((2.5, 3.15), STRUT + "voltage", color=VOLTAGE)
    c.text((2.1, 4.08), STRUT + "current")
