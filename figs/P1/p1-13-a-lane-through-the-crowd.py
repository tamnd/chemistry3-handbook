"""P1, Chapter 13, fig:gas-lane. Molecules of air to one scale: their size, their gaps, and the way of one of them to its next hit."""

import math

import numpy as np
from _p1_13 import AIR, PUSH, tint

from chb.figlib import BACK, FULL, figure

SIZE, FREE, EDGE = 0.365, 66.0, 3.45                    # nm: diameter and way to a hit from noaa1976, edge from the example
K, T, P = 1.380649e-23, 298.15, 1e5
WIDTH, HEIGHT = 76.0, 18.0                              # nm
ROOM = K * T / P * 1e27                                 # nm3 for one molecule
assert round(ROOM ** (1 / 3), 2) == EDGE and round(FREE / SIZE, -1) == 180 and 9 < EDGE / SIZE < 10
COUNT = round(WIDTH * HEIGHT * EDGE / ROOM)             # in a slice that is as thick as the edge of one cube
FROM, ANGLE = np.array([4.0, 4.6]), math.radians(8.0)
ALONG = np.array([math.cos(ANGLE), math.sin(ANGLE)])
TO = FROM + FREE * ALONG


def distance(p, a, b):
    """From the point p to the piece of a line from a to b."""
    t = min(max((p - a) @ (b - a) / ((b - a) @ (b - a)), 0), 1)
    return float(np.hypot(*(p - a - t * (b - a))))


@figure("p1-13-a-lane-through-the-crowd", size=(FULL, 1.75), kind="particles",
        alt="A slice of air, drawn to scale. More than 100 small dots lie far apart, without order. One of them has flown a lane of "
            "66 nm, through the whole picture, and it has hit another one there. A small dashed square of 3.45 nm shows the "
            "room for one molecule.")
def lane(c):
    rng = np.random.default_rng(66)
    across = np.array([-ALONG[1], ALONG[0]])
    target = TO + SIZE * (0.8 * ALONG + 0.6 * across)
    after = TO + 8.0 * np.array([math.cos(math.radians(243)), math.sin(math.radians(243))])
    square = (9.0, 11.0)
    middle = np.array(square) + EDGE / 2
    dots = [target, middle]
    while len(dots) < COUNT - 1:
        p = rng.uniform((0.3, 0.3), (WIDTH - 0.3, HEIGHT - 0.3))
        clear = distance(p, FROM, TO) > SIZE and distance(p, TO, after) > SIZE and min(np.hypot(*(p - q)) for q in dots) > SIZE
        words = [(35, 11.4, 4.2, 1.3), (22, 12.7, 9.5, 1.6), (*middle, EDGE / 2 + 0.3, EDGE / 2 + 0.3)]
        if clear and not any(abs(p[0] - x) < w and abs(p[1] - y) < h for x, y, w, h in words):
            dots.append(p)
    side = across * SIZE
    c.polygon([FROM + side, TO + side, TO - side, FROM - side], fill=tint(PUSH, 0.72), color="none", width=0, layer=BACK)
    c.polygon([(0, 0), (WIDTH, 0), (WIDTH, HEIGHT), (0, HEIGHT)], color="muted", width=0.6)
    for p in dots:
        c.circle(p, SIZE / 2, fill=AIR, color="none", width=0)
    c.circle(FROM, SIZE / 2, fill=tint(PUSH, 0.4), color=PUSH, width=0.4)
    c.circle(TO, SIZE / 2, fill=PUSH, color=PUSH, width=0.3)
    c.arrow(TO + 0.4 * (after - TO) / 8, after, color=PUSH, width=1.0)
    x, y = square
    c.polygon([(x, y), (x + EDGE, y), (x + EDGE, y + EDGE), (x, y + EDGE)], color="ink", width=0.8, dash="dashed")
    c.text((x + EDGE + 0.6, y + EDGE / 2), "room for one: 3.45 nm", pos="right")
    c.text((35, 11.4), "66 nm", color=PUSH)
    c.segment((0, -1.3), (10, -1.3), width=1.0)
    for a in (0, 10):
        c.segment((a, -1.7), (a, -0.9), width=1.0)
    c.text((10.7, -1.3), "10 nm", pos="right")
