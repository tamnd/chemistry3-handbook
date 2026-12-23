"""F2, Chapter 10, fig:mel-lab-ice. The three cups of the home lab at the start, with what is in each of them."""

import math
import random

from _f2_10 import MELT, STRANGER, crystal, tint

from chb.figlib import FULL, figure

COLOURS = "real"
CUPS = ((0, "0", "no salt", 0), (7.2, "5", "5 g of salt", 5), (14.4, "10", "10 g of salt", 10))


def ice(c, x, y, size, turn):
    pts = [(x + size * math.cos(turn + k * math.pi / 2 + math.pi / 4), y + size * math.sin(turn + k * math.pi / 2 + math.pi / 4)) for k in range(4)]
    c.path(pts, closed=True, fill="#EEF5FA", color="#7FA6C4", width=0.7)


@figure("f2-10-lab-three-cups", size=(FULL, 2.6), kind="drawing",
        alt="Three open plastic cups with ice cubes and water, marked 0, 5 and 10. The first has no salt, the second 5 grams and the third 10 grams of salt. An electronic thermometer with "
            "a thin probe and a long spoon stand in the first cup.")
def cups(c):
    c.view(-2.8, 17.6, -1.9, 7.2)
    for i, (x, mark, salt, grams) in enumerate(CUPS):
        rnd = random.Random(31 + i)
        low, high = 1.7, 2.25

        def wall(h, low=low, high=high):
            return low + (high - low) * h / 4.6
        c.path([(x - wall(0), 0), (x + wall(0), 0), (x + wall(3.3), 3.3), (x - wall(3.3), 3.3)], closed=True, fill=tint(MELT, 0.8), color=None)
        for row in range(4):
            for k in range(4):
                h = 0.55 + 0.82 * row
                ice(c, x + (k - 1.5) * 0.92 * wall(h) / 1.85 + rnd.uniform(-0.06, 0.06), h + rnd.uniform(-0.07, 0.07), 0.5, rnd.uniform(-0.5, 0.5))
        if i == 0:
            c.segment((x + 0.75, 0.75), (x + 0.75, 5.7), color="#7B858E", width=2.0)
            c.rounded_rect(x + 0.1, 5.7, x + 1.9, 7.0, 0.2, fill="#EDEFF1", color="ink", width=0.9)
            c.text((x + 1.0, 6.35), "0.0 °C", gap=0, size="small")
            c.path([(x - 0.5, 1.0), (x - 1.75, 6.6)], color="#7B858E", width=2.6)
            c.path([(x - 0.5 + 0.24 * math.cos(t / 5) - 0.02 * math.sin(t / 5), 0.75 + 0.42 * math.sin(t / 5)) for t in range(32)], closed=True, fill="#C9D0D6", color="#7B858E", width=0.8)
        for _ in range(4 * grams):
            h = rnd.uniform(3.35, 3.75)
            crystal(c, x + rnd.uniform(-0.8, 0.8) * wall(h), h, 0.07, rnd, colour=STRANGER, k=0.7, width=0.4)
        c.path([(x - wall(4.6), 4.6), (x - wall(0), 0), (x + wall(0), 0), (x + wall(4.6), 4.6)], width=1.2)
        for s in (-1, 1):
            c.segment((x + s * wall(4.6), 4.6), (x + s * (wall(4.6) + 0.15), 4.6), width=1.2)
        c.text((x, -0.6), rf"\textbf{{{mark}}}", gap=0)
        c.text((x, -1.4), salt, gap=0, size="small", color=STRANGER if grams else "ink")
    c.segment((-2.8, 0), (17.6, 0), width=1.0)
