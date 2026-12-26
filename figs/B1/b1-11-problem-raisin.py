"""B1, Chapter 11, fig:lip-raisin. Three glasses with one raisin each, at the start."""

import numpy as np
from _b1 import page
from _b1_11 import GREY, HEAD, SEA, heading, say, tint
from chb.figlib import FULL, figure

H = 2.4
SKIN = "#5B2A1E"


def raisin(c, x, y):
    t = np.linspace(0, 2 * np.pi, 73)[:-1]
    r = 1 + 0.07 * np.sin(9 * t + 1) + 0.04 * np.sin(5 * t)
    c.polygon(np.column_stack([x + 0.62 * r * np.cos(t), y + 0.42 * r * np.sin(t)]), color=SKIN, width=1.2, fill=tint(SKIN, 0.3))
    for d in (-0.32, -0.1, 0.12, 0.34):
        s = np.linspace(-0.26, 0.26, 12)
        c.path(np.column_stack([x + d + 0.05 * np.sin(14 * s + 9 * d), y + s * (1 - 0.8 * abs(d))]), color=SKIN, width=0.9)


@figure("b1-11-problem-raisin", size=(FULL, H), kind="drawing",
        alt="Three glasses with one wrinkled raisin each at the bottom. The first has water. The second has a thin syrup with a few green dots for sugar. The third has a syrup with 4.2 grams of sugar for each gram of water, with many dots.")
def f(c):
    page(c, FULL, H)
    rng = np.random.default_rng(8)
    for k, (name, words, dots) in enumerate((("water", "no sugar", 0), ("a thin syrup", "a little sugar", 12), ("a thick syrup", "4.2 g of sugar for each g of water", 85))):
        x, y, w = (2.1, 6.5, 10.9)[k], 1.35, 1.3
        c.polygon([(x - w, y), (x + w, y), (x + w, y + 2.75), (x - w, y + 2.75)], color=None, fill=SEA)
        spots = []
        while len(spots) < dots:
            q = np.array((rng.uniform(x - w + 0.12, x + w - 0.12), rng.uniform(y + 0.12, y + 2.62)))
            if ((q[0] - x) / 0.8) ** 2 + ((q[1] - y - 0.5) / 0.6) ** 2 > 1 and all(np.linalg.norm(q - s) > 0.17 for s in spots):
                spots.append(q)
                c.circle(q, 0.06, color=None, fill=HEAD)
        raisin(c, x, y + 0.5)
        c.path([(x - w, y + 3.3), (x - w, y), (x + w, y), (x + w, y + 3.3)], color=GREY, width=1.6)
        heading(c, x, 5.25, name)
        say(c, x, 0.7, words, GREY)
