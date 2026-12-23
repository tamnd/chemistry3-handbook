"""A1, Chapter 9, fig:grv-ring-photo. What we expect to see from above: the ring in one dish, and the empty dish beside it."""

import math

import numpy as np
from _a1_09 import STRUT, W, page

from chb.figlib import FULL, figure

H = 2.7
BLACK = "#1F2937"


@figure("a1-09-lab-ring-photo", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two round dishes from above on a dark cloth. In the left one a white ring runs near the edge, thick at some places, with fine white spots inside. The right one is empty and clear.")
def rings(c):
    page(c, FULL, H)
    c.polygon([(0.2, 1.0), (W - 0.2, 1.0), (W - 0.2, 6.7), (0.2, 6.7)], fill=BLACK, color=None)
    rng, y, r = np.random.default_rng(7), 3.85, 2.45
    for i, x in enumerate((3.6, W - 3.6)):
        c.circle((x, y), r, n=96, fill="#334155", color="#CBD5E1", width=1.6)
        c.circle((x, y), 0.86 * r, n=96, color="#64748B", width=0.8)
        if i == 0:
            n = 90
            wide = [0.05 + 0.05 * (math.sin(3 * t + 1) + 1) + 0.04 * rng.uniform() for t in (2 * math.pi * k / n for k in range(n))]
            out = [(x + 0.8 * r * math.cos(2 * math.pi * k / n), y + 0.8 * r * math.sin(2 * math.pi * k / n)) for k in range(n)]
            inn = [(x + (0.8 * r - wide[k]) * math.cos(2 * math.pi * k / n), y + (0.8 * r - wide[k]) * math.sin(2 * math.pi * k / n)) for k in range(n)]
            for k in range(n):
                m = (k + 1) % n
                c.polygon([out[k], out[m], inn[m], inn[k]], fill="white", color="white", width=0.4)
            for _ in range(110):
                q, t = 0.74 * r * math.sqrt(rng.uniform(0.02, 1)), rng.uniform(0, 2 * math.pi)
                c.circle((x + q * math.cos(t), y + q * math.sin(t)), rng.uniform(0.012, 0.035), n=8, fill="#E2E8F0", color=None)
    c.text((3.6, 0.5), STRUT + "\\textbf{R}, after three fillings")
    c.text((W - 3.6, 0.5), STRUT + "\\textbf{E}, empty all the time")
