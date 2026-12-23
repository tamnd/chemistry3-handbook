"""S2, Chapter 10, fig:wtr-wet-stone. A stone, and a hand lens that shows the holes in it with water inside."""

import math

import numpy as np

from _s2 import MATERIALS, SKY, WATER, WATER_EDGE, YARD, Art, ground, lens, oval, page, shadow, spline

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-wet-stone", size=(FULL, 2.7), kind="drawing",
        alt="A large grey stone lies on the ground. A hand lens is held over it. In the lens are grains of stone, and between the grains are small holes "
            "with blue water in them.")
def wet_stone(c):
    page(c, FULL, 2.7)
    ground(c, 0.05, 0.05, 13.4, 2.54 * 2.7 - 0.05, floor=2.9, wall=SKY, under=YARD)
    a = Art(c, (4.6, 0.95), 1.0)
    shadow(a, 3.7, 0.05)
    a.made(spline([(-3.6, 0.1), (-3.5, 1.6), (-2.4, 3.1), (-0.6, 3.75), (1.4, 3.4), (3.0, 2.3), (3.7, 0.9), (3.4, 0.1), (0, -0.05)]), "stone")
    r = 2.35
    q = Art(c, (8.7, 3.95))
    q.shape(oval((0, 0), r, r, n=80), WATER, None)
    rng = np.random.default_rng(5)
    for i in range(-3, 4):
        for j in range(-3, 4):
            x, y = 1.02 * (i + 0.5 * (j % 2)) + rng.uniform(-0.1, 0.1), 0.9 * j + rng.uniform(-0.1, 0.1)
            t = np.linspace(0, 2 * math.pi, 9, endpoint=False)
            g = np.asarray(spline(np.stack([x + rng.uniform(0.44, 0.58, 9) * np.cos(t), y + rng.uniform(0.4, 0.54, 9) * np.sin(t)], axis=1)))
            d = np.hypot(g[:, 0], g[:, 1])
            if d.min() < r - 0.05:
                g = g * np.minimum(1, (r - 0.02) / np.maximum(d, 1e-9))[:, None]
                q.shape(g, ("#C9C3BA", "#B4AFA8", "#D6CFC2")[(i + 2 * j) % 3], MATERIALS["stone"][1], 1.0)
    q.stroke([*oval((0, 0), r, r, n=80)], WATER_EDGE, 1.0, soft=False)
    lens(c, (8.7, 3.95), r, handle=-28)
