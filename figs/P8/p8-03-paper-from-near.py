import math
import random

from _p8_03 import EDGE, FILL, GREY, MAIN, MARK, STRUT, WATER, area, box, page, smooth, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-paper-from-near", size=(FULL, 2.35), kind="drawing",
        alt="Left, flat fibres cross each other in all directions. Water has filled the gaps on the left up to an uneven front, and an arrow "
            "winds through the gaps. Right, the simple picture: five straight tubes side by side, each full up to the same front.")
def paper(c):
    page(c, FULL, 2.35)
    x0, x1, y0, y1 = 0.2, 7.6, 1.0, 5.5
    front = smooth([(4.6, y0), (4.3, 1.7), (5.0, 2.5), (4.5, 3.3), (5.1, 4.1), (4.4, 4.8), (4.8, y1)])
    area(c, [(x0, y0), *front, (x0, y1)], WATER, 0.6)
    rng = random.Random(5)
    n = 0
    while n < 34:
        x, y, a = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(-75, 75)
        ln = rng.uniform(1.6, 2.6)
        q = [(x + ln * (t - 0.5) * math.cos(math.radians(a)), y + ln * (t - 0.5) * math.sin(math.radians(a)) + rng.uniform(-0.14, 0.14)) for t in (0, 0.33, 0.67, 1)]
        if any(not (x0 + 0.12 < u < x1 - 0.12 and y0 + 0.12 < v < y1 - 0.12) for u, v in q):
            continue
        s = smooth(q, 8)
        wet = sum(u for u, _ in q) / 4 < 4.6
        layer = FILL if n < 17 else MAIN
        c.path(s, color="#7A5410", width=8.0, layer=layer)
        c.path(s, color=tint("#D6B98C", 0.15 if wet else 0.55), width=6.4, layer=layer)
        n += 1
    c.rounded_rect(x0, y0, x1, y1, 0.05, color=GREY, width=0.7)
    way = smooth([(0.4, 3.3), (1.2, 2.9), (1.7, 3.7), (2.5, 3.3), (2.8, 2.4), (3.6, 2.6), (4.0, 3.4), (4.75, 3.2)])
    c.path(way[:-6], color=EDGE, width=2.2, layer=MARK)
    c.arrow(way[-8], way[-1], color=EDGE, width=2.2)
    c.text((3.9, 0.55), STRUT + "paper from near: the way winds")
    a, b, m = 8.9, 13.2, 11.5
    for i in range(5):
        y = 1.25 + i * 0.95
        box(c, a, y, m - 0.3, y + 0.5, WATER, 0.6)
        r = 0.25
        arc = [(m - r * math.cos(math.radians(t)), y + 0.25 + r * math.sin(math.radians(t))) for t in range(-90, 91, 6)]
        area(c, [(m - 0.3, y), *arc, (m - 0.3, y + 0.5)], WATER, 0.6)
        c.path(arc, color=EDGE, width=1.5, layer=MARK)
        for h in (y, y + 0.5):
            c.segment((a, h), (b, h), color="#7A5410", width=1.4, layer=MAIN)
    c.text((11.05, 0.55), STRUT + "our estimate: straight tubes")
