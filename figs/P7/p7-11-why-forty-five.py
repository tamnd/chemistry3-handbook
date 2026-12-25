"""P7, Chapter 11, fig:imp-why-forty-five. Three answers to one current."""

import math

from _p7 import page
from _p7_11 import CURRENT, STRUT, VOLTAGE, capacitor, resistor, say, swing, walker

from chb.figlib import FULL, figure

CASES = ((resistor, 0.0, "a resistor", "at once"), (capacitor, 0.25, "a layer", "a quarter late"), (walker, 0.125, "a walk", "an eighth late"))
assert CASES[2][1] == CASES[1][1] / 2


@figure("p7-11-why-forty-five", size=(FULL, 2.7), kind="map",
        alt="Three columns. Above, two turning arrows, with the solid voltage at the same place as the broken current for a resistor, a quarter of a turn behind it for a layer, and an eighth of a turn behind it for a walk. "
            "Below, the two waves in time with the same three delays.")
def late(c):
    page(c, FULL, 2.7)
    for k, (sign, late_by, name, words) in enumerate(CASES):
        x = 0.4 + 4.45 * k
        m = x + 1.95
        c.segment((x + 0.2, 6.35), (m - (0.08 if sign is capacitor else 0.4), 6.35), width=1.0)
        c.segment((m + (0.08 if sign is capacitor else 0.4), 6.35), (x + 3.7, 6.35), width=1.0)
        sign(c, m, 6.35)
        o = (m - 0.35, 4.35)
        c.circle(o, 1.0, color="light", width=0.6)
        a = -2 * math.pi * late_by
        c.arrow(o, (o[0] + 1.15 * math.cos(a), o[1] + 1.15 * math.sin(a)), color=VOLTAGE, width=1.7)
        c.arrow(o, (o[0] + 1.5, o[1]), color=CURRENT, width=1.1, dash="dashed")
        if late_by:
            c.arc(o, 0.5, -360 * late_by, 0, width=0.7)
            say(c, (o[0] + 0.72 * math.cos(a / 2), o[1] + 0.72 * math.sin(a / 2)), f"{360 * late_by:.0f}°", pos="center" if late_by > 0.2 else "right", gap=0)
        c.arrow((x, 2.05), (x + 3.95, 2.05), width=0.7)
        swing(c, x, x + 3.7, 2.05, 0.6, start=-0.25, turns=1.6, color=CURRENT, dash="dashed", width=1.1)
        swing(c, x, x + 3.7, 2.05, 0.95, ahead=-late_by, start=-0.25, turns=1.6, color=VOLTAGE, width=1.5)
        c.text((m, 0.4), STRUT + r"\textbf{" + name + "}: " + words)
    say(c, (3.4, 3.7), "voltage", color=VOLTAGE, pos="center", gap=0)
    say(c, (3.4, 5.1), "current", pos="center", gap=0)
