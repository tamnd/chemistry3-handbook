"""P7, Chapter 11, fig:imp-wrong-imaginary-is-not-real. Two shares of one voltage."""

import math

from _p7 import CATION, OXIDIZED, page
from _p7_11 import POINT, STRUT, VOLTAGE, say

from chb.figlib import FULL, figure

J1 = 5.0 / abs(POINT)                                  # mA/cm^2 for a wave of 5 mV
STEPPED, QUARTER = J1 * POINT.real, -J1 * POINT.imag   # mV
assert round(math.hypot(STEPPED, QUARTER), 9) == 5 and (round(STEPPED, 1), round(QUARTER, 1)) == (4.1, 2.9)


@figure("p7-11-wrong-imaginary-is-not-real", size=(FULL, 2.35), kind="map",
        alt="Left: an arrow with its two shares, 17.9 to the right and 12.8 upward. The upward share is crossed out in red. Right: three waves in time, the voltage of 5.0 millivolts, "
            "the share in step with the current, 4.1 millivolts high, and the share a quarter of a swing away, 2.9 millivolts high.")
def wrong(c):
    page(c, FULL, 2.35)
    o, u = (0.7, 1.4), 0.16
    p = (o[0] + u * POINT.real, o[1] - u * POINT.imag)
    c.arrow(o, (p[0], o[1]), color=OXIDIZED, width=2.0)
    c.arrow((p[0], o[1]), p, color="muted", width=2.0, dash="dashed")
    c.arrow(o, p, color=VOLTAGE, width=1.6)
    say(c, ((o[0] + p[0]) / 2, o[1]), "$Z' = 17.9$", pos="below", color=OXIDIZED, gap=4)
    m = (p[0], (o[1] + p[1]) / 2)
    for s in (-1, 1):
        c.segment((m[0] - 0.42, m[1] - 0.42 * s), (m[0] + 0.42, m[1] + 0.42 * s), color=CATION, width=2.0)
    say(c, (m[0] + 0.45, m[1]), "$-Z'' = 12.8$", gap=3)
    c.text((2.2, 4.6), STRUT + r"\textbf{wrong:} ``not real''", color=CATION)
    x0, x1, y = 6.9, 12.0, 3.0
    c.arrow((x0, y), (x1 + 0.3, y), width=0.7)
    n, turns, start = 200, 1.35, -0.15
    for fun, ink, dash, width in ((lambda a: STEPPED * math.cos(a) + QUARTER * math.sin(a), VOLTAGE, "solid", 1.7), (lambda a: STEPPED * math.cos(a), OXIDIZED, "solid", 1.0),
                                  (lambda a: QUARTER * math.sin(a), "ink", "dashed", 1.1)):
        c.curve([(x0 + (x1 - x0) * k / n, y + 0.36 * fun(2 * math.pi * (start + turns * k / n))) for k in range(n + 1)], color=ink, dash=dash, width=width)
    c.segment((x0, y - 1.8), (x0, y + 1.8), width=0.7)
    for v in (-5, 0, 5):
        c.segment((x0 - 0.08, y + 0.36 * v), (x0, y + 0.36 * v), width=0.7)
        say(c, (x0 - 0.1, y + 0.36 * v), "−5" if v < 0 else str(v), pos="left", gap=2)
    say(c, (x0 - 0.5, y + 2.25), "mV", gap=0)
    say(c, (7.9, y + 2.25), "the voltage", color=VOLTAGE, gap=0)
    say(c, (6.7, 0.75), "the share in step", color=OXIDIZED, gap=0)
    say(c, (10.0, 0.75), "the share a quarter away", gap=0)
