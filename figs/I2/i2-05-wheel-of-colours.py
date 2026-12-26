"""I2, Chapter 5, fig:hue-wheel. Six colours in a wheel: taken away and left are across from each other."""

import math

import numpy as np
from _i2_05 import bite, colour, light, page, square
from chb.figlib import FULL, figure

COLOURS = "real"
WHEEL = (("blue", 460), ("blue-green", 500), ("green", 532), ("yellow", 578), ("red", 645), ("purple", None))


@figure("i2-05-wheel-of-colours", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left: a wheel with six fields in the order blue, blue-green, green, yellow, red, purple. Blue lies across from yellow, blue-green across from red, green across "
            "from purple. Right: three pairs in rows, taken blue, left yellow; taken blue-green, left red; taken green, left purple.")
def wheel_of_colours(c):
    page(c, FULL, 2.6)
    o, r = (3.5, 3.4), 2.0
    for k, (name, nm) in enumerate(WHEEL):
        mid = math.radians(120 - 60 * k)
        hue = light(nm) if nm else colour(np.power(10.0, -2.2 * bite(535, 95)))
        arc = [(o[0] + r * math.cos(mid + math.radians(f)), o[1] + r * math.sin(mid + math.radians(f))) for f in range(-30, 31, 3)]
        c.polygon([o, *arc], fill=hue, color="white", width=2.0)
        at = (o[0] + (r + 0.15) * math.cos(mid), o[1] + (r + 0.15) * math.sin(mid))
        c.text(at, r"\strut " + name, pos="right" if math.cos(mid) > 0 else "left", gap=0)
    c.text((3.5, 0.4), r"\strut a first guess, for one narrow band", gap=0, color="muted")
    c.text((8.3, 5.6), r"\strut taken", gap=0, color="muted")
    c.text((10.9, 5.6), r"\strut left", gap=0, color="muted")
    for y, a, nm, b in ((4.6, "blue", 460, "yellow"), (3.3, "blue-green", 500, "red"), (2.0, "green", 532, "purple")):
        square(c, 7.4, y, light(nm), 0.75)
        c.text((7.95, y), r"\strut " + a, pos="right", gap=0)
        c.arrow((9.75, y), (10.25, y), color="muted", width=1.0)
        square(c, 10.8, y, colour(np.power(10.0, -1.6 * bite(nm))), 0.75)
        c.text((11.35, y), r"\strut " + b, pos="right", gap=0)
    c.text((9.9, 0.4), r"\strut and the other way round", gap=0, color="muted")
