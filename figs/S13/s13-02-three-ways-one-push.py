"""S13, Chapter 2, fig:foi-three-ways. Far, near and head-on, each way computed, with the push at the nearest point. The
lengths of the arrows go with one over the square of the distance, each times the same number."""

import math

from _s13_02 import BACKWAY, PROTON, WAY, alpha, clip, way

from chb.figlib import FULL, figure

PANELS = (("far: a small push", 3.0), ("near: a large push", 0.9), ("head-on: straight back", 1e-4))


@figure("s13-02-three-ways-one-push", size=(FULL, 1.6), panels=3, kind="drawing",
        alt="Three pictures of a nucleus and a way past it. Far: the way bends a little, and the arrow for the push is short. Near: "
            "the way bends much, and the arrow is long. Head-on: the particle stops in front of the nucleus and goes back, "
            "and the arrow is the longest.")
def three_ways(*panels):
    for c, (words, p) in zip(panels, PANELS):
        line, turn = way(p)
        left = -5.9 if turn > 170 else -4
        c.view(left, left + 8, -1.1, 4.3)
        k = min(range(len(line)), key=lambda i: math.hypot(*line[i]))
        x, y = line[k]
        d = math.hypot(x, y)
        long = 4.6 / d ** 2
        q = clip(line, -3.8, 3.7, -1.1, 4.1)
        if turn > 170:
            c.path([(-5.7, 0), (-1.0, 0)], color=WAY, width=1.1)
            c.arrow((-1.0, 0.45), (-5.7, 0.45), color=BACKWAY, width=1.3)
            c.arrow((-1.0, 0.9), (-1.0 - long, 0.9), color=PROTON, width=2.2)
        else:
            end = q[-1]
            c.path([s for s in q[::5] if math.dist(s, end) > 0.6] + [end], color=WAY, width=1.1, arrow="->")
            c.arrow((x, y), (x + long * x / d, y + long * y / d), color=PROTON, width=1.8 if long > 1 else 0.7)
        alpha(c, 0, 0, 0.32)
        c.caption = words
