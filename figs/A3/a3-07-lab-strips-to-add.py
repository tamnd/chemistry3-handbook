"""A3, Chapter 7, fig:ift-strips. Three waves with one, two and three waves in 24 places, and their numbers."""

import math

import numpy as np
from _a3_07 import ONE, THREE, TWO, curve, frame, line, page, say
from chb.figlib import FULL, figure


@figure("a3-07-lab-strips-to-add", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="A sheet with three strips. Each has the same 24 places, numbered 0 to 23. The first strip has one wave, the second two, the third three. Under each place stands its number between 1 and minus 1, with one decimal.")
def lab_strips(c):
    page(c, FULL, 3.6)
    for k, hue in ((1, ONE), (2, TWO), (3, THREE)):
        y = 10.0 - 2.85 * k
        g = frame(c, (-0.5, 23.5), (-1, 1), (0.75, y, 13.35, y + 1.35))
        line(c, g, -0.5, 0, 23.5, 0)
        curve(c, g, lambda t, m=k: np.cos(2 * np.pi * m * t / 24), hue, 1.2, n=500)
        say(c, 0.35, y + 0.68, str(k), bold=True, hue=hue)
        for j in range(24):
            v = round(math.cos(2 * math.pi * k * j / 24) + 1e-9, 1) + 0.0
            c.circle(tuple(g(j, math.cos(2 * math.pi * k * j / 24))), 0.065, fill=hue, color=hue)
            words = f"{abs(v):.1f}" if abs(v) < 1 else "1"
            say(c, g(j, 0)[0], y - 0.35, r"\scriptsize " + ("0" if v == 0 else (r"$-$\kern-0.7pt " if v < 0 else "") + words), small=True)
            say(c, g(j, 0)[0], y - 0.78, str(j), small=True, hue="muted")
        c.segment((0.1, y - 1.1), (13.35, y - 1.1), color="light", width=0.8)
