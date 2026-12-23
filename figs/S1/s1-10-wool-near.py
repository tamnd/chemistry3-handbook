"""S1, Chapter 10, fig:frm-wool-near. A thread of a jumper in a hand lens: it is made of many thin hairs."""

import math

import numpy as np
from _s1 import CM, Art, ground, lens, oval, page
from _s1_10 import YARN_LINE, jumper

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-wool-near", size=(FULL, 2.6), kind="drawing",
        alt="On the left a red jumper with a loose thread at its foot. On the right a hand lens over the thread. In the lens the thread is thick, and many "
            "thin hairs turn round each other. Some hairs stick out.")
def wool_near(c):
    page(c, FULL, 2.6)
    ground(c, 0.05, 0.05, 13.4, CM * 2.6 - 0.05)
    a = Art(c)
    way = [(4.0, 1.5), (4.7, 0.95), (5.4, 1.4), (6.2, 2.6), (7.5, 3.2)]
    a.stroke(way, YARN_LINE, 4.0)
    a.stroke(way, "#E4483C", 2.6)
    jumper(Art(c, (3.05, 1.2), 1.95))
    r, m = 2.4, np.array([8.0, 3.35])
    a.shape(oval(m, r, r, n=80), "#FFFFFF", None)


    def hair(p, color, width):
        """A line of the thread, only where the lens shows it."""
        q = np.asarray(p, float)
        run = []
        for u in [*q, None]:
            if u is not None and np.hypot(*u) < r - 0.05:
                run.append(m + u)
            elif len(run) > 1:
                a.stroke(run, color, width, soft=False)
                run = []


    t = np.linspace(-2.7, 2.7, 140)
    g = math.radians(24)
    turn = np.array([(math.cos(g), math.sin(g)), (-math.sin(g), math.cos(g))])
    body = np.stack([np.r_[t, t[::-1]], np.r_[0 * t - 0.8, 0 * t + 0.8]], axis=1) @ turn
    body = np.array([u if np.hypot(*u) < r - 0.06 else u / np.hypot(*u) * (r - 0.06) for u in body])
    a.shape(m + body, "#F0685C", None)
    for k in range(15):
        phase = 2 * math.pi * k / 15
        w = np.stack([t, 0.8 * np.cos(1.5 * t + phase)], axis=1) @ turn
        front = np.sin(1.5 * t + phase) > -0.1
        for s in np.split(np.arange(len(t)), np.where(np.diff(front.astype(int)) != 0)[0] + 1):
            if front[s[0]] and len(s) > 1:
                hair(w[s], YARN_LINE if k % 3 else "#FFB9AE", 1.5)
    for x, y0, y1, d in ((-1.7, 0.75, 1.5, 0.7), (-0.6, 0.78, 1.35, -0.5), (0.7, 0.78, 1.6, 0.5), (1.5, 0.7, 1.25, 0.6), (-1.2, -0.78, -1.4, 0.6), (0.2, -0.78, -1.5, -0.6), (1.3, -0.75, -1.3, 0.5)):
        u = np.linspace(0, 1, 16)
        hair(np.stack([x + d * u + 0.12 * np.sin(6 * u), y0 + (y1 - y0) * u ** 0.7], axis=1) @ turn, "#C2382D", 1.6)
    lens(c, m, r, handle=-20)
