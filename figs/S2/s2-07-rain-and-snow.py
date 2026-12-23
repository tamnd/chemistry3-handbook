"""S2, Chapter 7, fig:rai-rain-and-snow. One cloud over a cold hill, where it snows, and over a warm field, where it rains."""

import math

import numpy as np
from _s2 import CM, GRASS, SKY, Art, box, page, spline
from _s2_07 import flake, rain
from _s2_steam import whitecloud
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-rain-and-snow", size=(FULL, 3.0), kind="drawing",
        alt="One long grey cloud. Under its left part is a high hill with snow on it, and flakes of snow fall there. Under its right part is a low "
            "green field with flowers, and drops of rain fall there.")
def rain_and_snow(c):
    page(c, FULL, 3.0)
    h = CM * 3.0 - 0.05
    f = box(0.05, 0.05, 13.41, h, 0.3)
    a = Art(c)
    a.shape(f, SKY, None)
    hill = [(0.05, 0.9), (0.05, 2.9), (0.9, 3.5), (2.2, 4.1), (3.6, 3.75), (5.0, 2.6), (6.2, 1.7), (7.6, 1.2), (7.6, 0.9)]
    a.shape([*spline(hill[1:-1], closed=False), hill[-1], hill[0]], "#B9C3A4", "#7F8E6A", 1.2)
    a.shape([*spline([(0.05, 2.9), (0.9, 3.5), (2.2, 4.1), (3.6, 3.75), (5.0, 2.6)], closed=False), *spline([(4.3, 2.75), (3.6, 2.45), (2.7, 2.8), (1.8, 2.35), (0.9, 2.6), (0.05, 2.15)], closed=False)], "#FFFFFF", "#9FB7C6", 1.1)
    a.shape(np.array([(x, min(y, 1.35)) for x, y in f]), GRASS, None)
    for x in (8.4, 9.6, 11.0, 12.4):
        y = 0.55 + 0.25 * (round(x) % 2)
        a.stroke([(x, y - 0.3), (x, y)], "#3F7D3A", 1.8, soft=False)
        for k in range(5):
            t = 2 * math.pi * k / 5
            a.dot((x + 0.13 * math.cos(t), y + 0.13 * math.sin(t)), 0.09, "#FFFFFF", "#C9B99C", 0.6)
        a.dot((x, y), 0.08, "#F6C34C")
    top = [(1.1 * i, 0.5 - 0.12 * (i % 2) - 0.02 * i * i, 0.82 - 0.05 * (abs(i) > 3)) for i in range(-4, 5)]
    foot = [(1.25 * i, -0.1, 0.66) for i in range(-3, 4)]
    whitecloud(Art(c, (6.73, 6.05), 1.1), [(-5.1, 0.0, 0.58), (5.1, 0.0, 0.58), *top, *foot], line="#6F7B88", fill="#D5DBE1", shade="#A9B2BC")
    for i, x in enumerate((1.0, 1.9, 2.8, 3.7, 4.6, 5.5)):
        flake(a, (x, 4.85 - 0.3 * (i % 2)), 0.2, "#4F86B8")
    for x, y in ((4.6, 3.75), (5.5, 3.6), (5.6, 2.9)):
        flake(a, (x, y), 0.2, "#4F86B8")
    rain(a, 7.6, 12.0, 1.6, 5.0, 0.15)
    c.path(f, closed=True, color="#C9B99C", width=1.0)
