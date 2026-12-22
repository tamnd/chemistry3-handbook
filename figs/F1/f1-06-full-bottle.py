"""F1, Chapter 6, fig:var-full-bottle. A steel bottle full of water to the cap, at 25 and at 35 degrees Celsius."""

import math

from _f1_06 import HOLD_V

from chb.figlib import BACK, FULL, figure, tint

WATER = "#8FB8D6"
STEEL = "#8A9199"


def bottle(c, x):
    """A bottle with thick walls, cut open, and water up to the cap. Its middle is at x."""
    out = [(-1.25, 0.0), (-1.25, 3.0), (-0.95, 3.6), (-0.52, 3.95), (-0.52, 4.7), (0.52, 4.7), (0.52, 3.95), (0.95, 3.6), (1.25, 3.0), (1.25, 0.0)]
    into = [(-0.97, 0.28), (-0.97, 2.92), (-0.72, 3.4), (-0.28, 3.77), (-0.28, 4.7), (0.28, 4.7), (0.28, 3.77), (0.72, 3.4), (0.97, 2.92), (0.97, 0.28)]
    c.polygon([(x + a, b) for a, b in out], fill=tint(STEEL, 0.35), color="ink", width=0.9, layer=BACK)
    c.polygon([(x + a, b) for a, b in into], fill=tint(WATER, 0.4), color="ink", width=0.7)
    c.polygon([(x - 0.68, 4.45), (x + 0.68, 4.45), (x + 0.68, 5.1), (x - 0.68, 5.1)], fill=STEEL, color="ink", width=0.9)


def thermometer(c, x, y, celsius):
    """A thermometer with a scale from 0 to 50 degrees Celsius on a length of 3 cm."""
    h = 3.0 * celsius / 50
    c.rounded_rect(x - 0.14, y, x + 0.14, y + 3.4, 0.13, fill="white", width=0.8)
    c.circle((x, y - 0.1), 0.27, fill=HOLD_V, color="ink", width=0.8)
    c.polygon([(x - 0.07, y), (x + 0.07, y), (x + 0.07, y + 0.1 + h), (x - 0.07, y + 0.1 + h)], fill=HOLD_V, color="none", width=0)
    for t in (0, 10, 20, 30, 40, 50):
        c.segment((x + 0.14, y + 0.1 + 0.06 * t), (x + 0.3, y + 0.1 + 0.06 * t), width=0.6)
    c.text((x + 0.42, y + 0.1 + h), f"{celsius} °C", pos="right", gap=0)


@figure("f1-06-full-bottle", size=(FULL, 2.35), kind="drawing",
        alt="Two pictures of the same steel bottle, cut open. Water fills it to the cap, and there is no bubble of air. On the "
            "left a thermometer shows 25 degrees Celsius, and the pressure is 1 bar. On the right the sun shines on it, the "
            "thermometer shows 35 degrees, and the pressure is a question mark.")
def full_bottle(c):
    c.segment((-0.4, 0), (15.2, 0), color="muted", width=0.8, layer=BACK)
    for x, celsius, words in ((1.6, 25, "1 bar"), (11.0, 35, "? bar")):
        bottle(c, x)
        c.text((x, 1.7), words, pos="center")
        thermometer(c, x + 2.3, 0.5, celsius)
    c.arrow((6.3, 2.3), (8.7, 2.3), color=HOLD_V, width=2.4)
    c.text((7.5, 2.85), "10 K warmer", pos="center")
    sun = (14.4, 4.5)
    c.circle(sun, 0.42, fill=tint("#D9A400", 0.3), color="ink", width=0.8)
    for i in range(10):
        a = 2 * math.pi * i / 10
        c.segment((sun[0] + 0.58 * math.cos(a), sun[1] + 0.58 * math.sin(a)), (sun[0] + 0.82 * math.cos(a), sun[1] + 0.82 * math.sin(a)), width=0.9)
