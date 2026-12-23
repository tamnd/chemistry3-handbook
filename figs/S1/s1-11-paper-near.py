"""S1, Chapter 11, fig:new-paper-near. The torn edge of a page of a newspaper in a hand lens: many thin threads that lie across each other."""

import math
import random

import numpy as np
from _s1 import CM, Art, ground, lens, oval, page
from _s1_11 import NEWS, PRINT

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-11-paper-near", size=(FULL, 2.6), kind="drawing",
        alt="On the left a piece of a newspaper with a torn edge. On the right a hand lens over the edge. In the lens the paper is a mat of many thin threads "
            "that lie across each other. At the edge the threads stick out one by one.")
def paper_near(c):
    page(c, FULL, 2.6)
    ground(c, 0.05, 0.05, 13.4, CM * 2.6 - 0.05)
    a, rng = Art(c), random.Random(8)
    edge = [(4.75 + rng.uniform(-0.2, 0.2) + 0.25 * math.sin(1.9 * y), y) for y in np.arange(0.7, 6.0, 0.22)]
    a.shape([(0.8, 0.7), *edge, (4.75, 5.9), (0.8, 5.9)], NEWS, PRINT, 1.3)
    a.stroke([(1.15, 5.35), (4.2, 5.35)], PRINT, 6.0, soft=False)
    for y in np.arange(1.05, 4.95, 0.33):
        a.stroke([(1.15, y), (4.2, y)], PRINT, 1.3, soft=False)
    for x, y in edge:                                        # short threads at the edge
        a.stroke([(x - 0.03, y), (x + 0.12 + rng.uniform(0, 0.08), y + rng.uniform(-0.08, 0.08))], "#9A958A", 0.8, soft=False)
    r, m = 2.6, np.array([8.35, 3.35])
    a.shape(oval(m, r, r, n=80), "#FFF6E3", None)

    def seen(p, color, width):
        """A line, only where the lens shows it."""
        run = []
        for u in [*p, None]:
            if u is not None and np.hypot(*u) < r - 0.06:
                run.append(m + u)
            elif len(run) > 1:
                a.stroke(run, color, width, soft=False)
                run = []

    mat = [(r - 0.05) * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0.42 * math.pi, 1.58 * math.pi, 40)]
    a.shape(m + np.array(mat), "#E4E0D2", None)
    t = np.linspace(-1, 1, 26)
    for k in range(190):
        x, y, g = rng.uniform(-r, 0.45), rng.uniform(-r, r), rng.uniform(0, math.pi)
        if k % 5 == 0:                                       # some of them stick out at the edge
            x, g = rng.uniform(0.1, 0.8), rng.uniform(-0.7, 0.7)
        long, bend = rng.uniform(0.6, 1.1), rng.uniform(-0.3, 0.3)
        q = np.stack([long * t, bend * (1 - t * t)], axis=1) @ np.array([(math.cos(g), math.sin(g)), (-math.sin(g), math.cos(g))]) + (x, y)
        if q[:, 0].max() > 1.75:
            continue
        seen(q, "#8D8877", 3.6)
        seen(q, rng.choice(("#FFFFFF", "#F6F2E6", "#EDE8D8")), 2.2)
    lens(c, m, r, handle=-20)
