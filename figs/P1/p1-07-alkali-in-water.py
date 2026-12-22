"""P1, Chapter 7, fig:per-alkali-in-water. A grain of lithium, of sodium and of potassium on water. A drawing."""

import numpy as np
from _p1_07 import tint

from chb.figlib import FULL, figure

WATER, METAL = "#7DB7DE", "#9AA3AE"
LILAC, FLAME = "#A78BCB", "#8B5CF6"


def dish(c, name, words):
    c.polygon([(0.4, 0.8), (9.6, 0.8), (9.6, 4.2), (0.4, 4.2)], fill=tint(WATER, 0.55), color="none", width=0)
    c.path([(0.4, 5.3), (0.4, 0.8), (9.6, 0.8), (9.6, 5.3)], width=1.4)
    c.segment((0.4, 4.2), (9.6, 4.2), width=0.8, color="#4B8DB8")
    c.text((5, 8.75), name, pos="center", size="normalsize")
    c.text((5, -0.05), words, pos="center")
    c.view(0, 10, -0.8, 9.3)


def bubbles(c, x, n, seed, wide):
    r = np.random.default_rng(seed)
    for _ in range(n):
        c.circle((x + r.uniform(-wide, wide), 4.2 + abs(r.normal(0, 0.55))), r.uniform(0.09, 0.2), color="#4B8DB8",
                 fill="white", width=0.6)


@figure("p1-07-alkali-in-water", size=(FULL, 1.9), panels=3, kind="drawing",
        alt="Three dishes with water, side by side. Lithium: a grey lump floats and bubbles rise round it. Sodium: a "
            "shiny ball with a wake of bubbles behind it runs over the water. Potassium: a ball with a violet flame over "
            "it.")
def alkali_in_water(li, na, k):
    dish(li, "lithium", "fizzes")
    bubbles(li, 5, 26, 3, 1.5)
    li.polygon([(4.0, 3.9), (4.2, 4.8), (5.2, 5.0), (6.0, 4.6), (5.9, 3.9)], fill=tint(METAL, 0.2), width=0.9)
    dish(na, "sodium", "melts and runs")
    bubbles(na, 6.4, 30, 5, 1.6)
    na.circle((3.6, 4.35), 0.72, fill=tint(METAL, 0.45), width=0.9)
    na.arrow((3.0, 6.0), (1.1, 6.0), width=1.2)
    dish(k, "potassium", "catches fire")
    for s, share in ((1.0, 0.45), (0.55, 0.8)):
        k.path([(5 - 1.2 * s, 4.5), (5 - 1.35 * s, 5.4), (5 - 0.6 * s, 4.7 + 1.9 * s), (5.1, 4.7 + 3.3 * s),
                (5 + 0.75 * s, 4.7 + 1.7 * s), (5 + 1.3 * s, 5.4), (5 + 1.15 * s, 4.5)], fill=tint(LILAC, share), color=FLAME,
               width=0.7, closed=True, smooth=True)
    bubbles(k, 2.9, 9, 8, 0.8)
    bubbles(k, 7.1, 9, 9, 0.8)
    k.circle((5, 4.4), 0.72, fill=tint(METAL, 0.45), width=0.9)
