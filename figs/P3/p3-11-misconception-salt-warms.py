"""P3, Chapter 11, fig:osm-salt-warms. Temperature against time in a cup of ice and in a cup of ice with salt, a sketch."""

import math

from _p3_11 import BRINE, ICE, curve, draw, page, physics, top, words

from chb.figlib import WIDE, figure


def salted(t):
    """A sketch: a fast fall while the salt works, a slow way back while ice is left, and the warming at the end."""
    low = -16 * (1 - math.exp(-t / 0.35)) * math.exp(-t / 5.5)
    return low + (0 if t < 7 else 0.9 * (t - 7) ** 1.6)


@figure("p3-11-misconception-salt-warms", size=(WIDE, 2.8), aspect="auto", kind="graph",
        alt="A sketch of temperature against time for two cups in a warm room. The cup with ice stays at 0 degrees for the whole time. The cup with ice and salt starts at 0, falls fast to about minus 14 degrees and comes back slowly.")
def warms(c):
    page(c, WIDE, 2.8)
    f = physics.Frame(c, (0, 10), (-18, 8), box=(1.2, 0.9, 10.4, 6.4))
    f.axes("", "", "", "", xticks=[], yticks=[-15, -10, -5, 0, 5], over=0.12)
    top(c, 6.8, "°C", 0.6)
    words(c, 5.8, 0.4, "time", "mutedtext")
    draw(c, f, [(0, 0), (9.8, 0)], ICE, 2.2)
    draw(c, f, curve(salted, 0, 9.8, 160), BRINE, 2.2)
    words(c, *f(3.6, 1.7), "ice and nothing else: stays at 0 °C", ICE)
    words(c, *f(3.6, -13.0), "ice with salt: falls first", BRINE, pos="right")
    words(c, *f(6.2, -8.0), "then comes back", BRINE, pos="right")
