"""P7, Chapter 11, fig:imp-wave-and-late-wave. One measurement: an electrode, two waves in time, one point."""

import math

from _p7 import ion, liquid, meter, page, plate, vessel
from _p7_11 import CURRENT, MARK, POINT, STRUT, VOLTAGE, computed, plane, say, swing

from chb.figlib import FULL, figure

AHEAD = -math.atan2(POINT.imag, POINT.real) / 2 / math.pi          # parts of a swing
assert round(1000 * AHEAD / 310, 2) == 0.32 and round(5.0 / abs(POINT), 3) == 0.227


@figure("p7-11-wave-and-late-wave", size=(FULL, 2.45), kind="three-views",
        alt="Left: a metal strip with electrons at its skin in a liquid, positive ions in front, and an instrument with a wave on its display. Middle: the voltage wave of 5 millivolts and the "
            "current wave, whose top comes 0.32 milliseconds earlier. Right: one point with real part 17.9 and minus imaginary part 12.8 ohm square centimetres, at the end of an arrow of 22.0 and 36 degrees.")
def views(c):
    page(c, FULL, 2.45)
    # the electrode
    liquid(c, 0.3, 0.9, 3.7, 3.3)
    plate(c, 0.75, 1.1, 1.25, 4.3)
    vessel(c, 0.3, 0.9, 3.7, 3.7)
    plate(c, 3.05, 1.1, 3.3, 4.3)
    for k in range(4):
        ion(c, 1.52, 1.4 + 0.48 * k, 1, r=0.15)
        c.segment((1.02, 1.4 + 0.48 * k), (1.17, 1.4 + 0.48 * k), width=1.0, layer=MARK)
    c.polyline([(1.0, 4.3), (1.0, 5.1), (1.6, 5.1)], width=0.9)
    c.polyline([(3.17, 4.3), (3.17, 5.1), (2.5, 5.1)], width=0.9)
    meter(c, 2.05, 5.1, r=0.5, letter="")
    swing(c, 1.72, 2.38, 5.1, 0.2, start=0.25, turns=1, color=VOLTAGE, width=1.2, layer=MARK)
    c.text((2.0, 0.42), STRUT + "metal and liquid")
    # two waves
    x0, x1, y = 4.5, 8.7, 3.0
    c.arrow((x0, y), (x1 + 0.25, y), width=0.7)
    turns, start = 1.35, -0.25
    swing(c, x0, x1, y, 1.35, start=start, turns=turns, color=VOLTAGE)
    swing(c, x0, x1, y, 0.95, ahead=AHEAD, start=start, turns=turns, color=CURRENT, dash="dashed", width=1.1)

    def at(phase):
        return x0 + (x1 - x0) * (phase - start) / turns
    c.segment((at(0), y), (at(0), y + 1.75), width=0.6, color="muted")
    c.segment((at(-AHEAD), y), (at(-AHEAD), y + 1.75), width=0.6, color="muted")
    say(c, (at(-AHEAD), y + 1.95), "0.32 ms", pos="above", gap=0)
    c.arrow((at(0) + 0.02, y + 1.72), (at(-AHEAD) - 0.02, y + 1.72), width=0.8)
    say(c, (at(0.1), y + 1.15), "voltage", color=VOLTAGE, gap=3)
    say(c, (at(0.34), y - 1.2), "current", pos="left", gap=1)
    say(c, (x1 + 0.2, y), "time", pos="below", gap=3)
    c.text(((x0 + x1) / 2, 0.42), STRUT + "two waves")
    # the point
    f = plane(c, 10.3, 1.7, 0.115, (0, 25), (0, 20), (0, 10, 20), (0, 10, 20))
    c.arrow(f(0, 0), f(POINT.real - 0.5, -POINT.imag - 0.36), width=1.1)
    computed(c, f, POINT, r=0.09)
    say(c, f(8.2, 6.6), "22.0", pos="above left", gap=1)
    say(c, f(8.0, 2.3), "36°", pos="right", gap=0)
    c.arc(f(0, 0), 0.85, 0, 35.7, width=0.7)
    c.text((11.8, 0.42), STRUT + "one point")
