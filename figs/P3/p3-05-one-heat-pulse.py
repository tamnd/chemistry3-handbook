"""P3, Chapter 5, fig:low-pulse. One push of heat into 0.6489 mol of benzoic acid at 90 K, with simulated readings."""

import math
import random

from _p3_05 import HEAT, WORK, C, dot, page, physics, rect, tint, top, words

from chb.figlib import FULL, figure

N, Q, START, ON, OFF = 0.6489, 117.1, 88.50, 6.0, 14.0             # mol, J, K, and the minutes of the heater


def reading(t):
    """The temperature at the minute t. While the heater runs the thermometer near it is a little ahead."""
    step = Q / N / C(90.0)
    T = START + step * min(1.0, max(0.0, (t - ON) / (OFF - ON)))
    ahead = 0.22 * (1 - math.exp(-(t - ON) / 0.6)) if ON < t <= OFF else 0.22 * math.exp(-(t - OFF) / 0.6) if t > OFF else 0.0
    return T + ahead


@figure("p3-05-one-heat-pulse", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Temperature against time. It stands at 88.50 K for six minutes, climbs evenly while the heater gives 117.1 J in eight minutes, and stands at 91.50 K afterwards. "
            "The step is 3.00 K.")
def pulse(c):
    page(c, FULL, 2.9)
    end = START + Q / N / C(90.0)
    assert round(end, 2) == 91.50 and round(Q / N, 1) == 180.5
    f = physics.Frame(c, (0, 21), (88, 92.4), box=(1.2, 1.1, 13.0, 6.5))
    a, b = f(ON, 88), f(OFF, 92.4)
    rect(c, a[0], a[1], b[0], b[1], tint(HEAT, 0.88), None)
    f.axes("", "", "", "", xticks=(0, 5, 10, 15, 20), yticks=(88, 89, 90, 91, 92))
    rng = random.Random(11)
    for k in range(41):
        t = 0.5 * k
        dot(c, f(t, reading(t) + rng.gauss(0, 0.012)), WORK, 0.06)
    for y in (START, end):
        c.segment(tuple(f(ON - 0.3 if y > START else 0, y)), tuple(f(20.6 if y > START else OFF + 3.2, y)), color="muted", width=0.8, dash="dashed")
    c.arrow(tuple(f(OFF + 2.6, START)), tuple(f(OFF + 2.6, end)), color="ink", width=1.4, both=True)
    words(c, *(f(OFF + 2.6, 90) + (0.15, 0)), "3.00 K", pos="right")
    words(c, *f(3.0, 88.85), "88.50 K")
    words(c, *f(18.4, 91.85), "91.50 K")
    words(c, *f(10.0, 92.0), "heater on", HEAT)
    words(c, *f(11.4, 88.75), "117.1 J", HEAT)
    words(c, *f(3.0, 91.85), "simulated", "mutedtext")
    top(c, 7.0, "temperature in K")
    words(c, 7.1, 0.35, "time in minutes")
