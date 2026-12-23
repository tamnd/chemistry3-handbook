"""E1, Chapter 9, fig:scl-hand. Four things before any bottle."""

import math

from _e1 import WATER, page
from _e1_09 import IRON
from _e1_09b import HAIR, basin, bend, frame, full, hairs, pipe

from chb.figlib import FULL, figure, tint


@figure("e1-09-first-the-hand", size=(FULL, 2.0), kind="drawing",
        alt="Four frames. One: a sieve lies in the drain and holds hair back. Two: a strip with hooks pulls hair out of the drain. Three: a "
            "plunger stands over the drain, with arrows up and down. Four: the bent part of the pipe is taken off, over a bucket.")
def hand(c):
    page(c, FULL, 2.0)
    w, g = 3.2, 0.2
    for k, t in enumerate(("a sieve", "a hook", "a plunger", "the bend")):
        x0 = 0.05 + k * (w + g)
        frame(c, x0, 0.1, w, 4.35, t, k + 1)
        x, y = x0 + 1.15, 2.6
        if k < 3:
            pts, low = bend(x, y, 0.5, 1.0, 0.5)
            pipe(c, pts, 0.45, full(pts, low, x, 0.5, 0.2))
            basin(c, x if k else x, y, 1.9, 0.7, 0.45, 0.35 if k == 2 else 0)
        if k == 0:
            c.path([(x - 0.42, y + 0.14), (x - 0.2, y + 0.02), (x + 0.2, y + 0.02), (x + 0.42, y + 0.14)], color="ink", width=2.0, dash="dashed")
            hairs(c, (x, y + 0.27), 0.6, 6, 0.3)
        elif k == 1:
            c.segment((x, y + 1.5), (x, y - 0.7), color="#1D4ED8", width=2.0)
            for j in range(5):
                c.segment((x, y - 0.65 + 0.2 * j), (x + (0.13 if j % 2 else -0.13), y - 0.53 + 0.2 * j), color="#1D4ED8", width=1.1)
            hairs(c, (x, y - 0.4), 0.38, 6, 0.4)
            c.arrow((x + 0.4, y + 0.9), (x + 0.4, y + 1.55), width=1.3)
        elif k == 2:
            c.path([(x + 0.42 * math.cos(math.radians(a)), y + 0.1 + 0.4 * math.sin(math.radians(a))) for a in range(0, 181, 10)], closed=True, color=HAIR, width=1.1, fill=tint(HAIR, 0.4))
            c.segment((x, y + 0.5), (x, y + 1.6), color=HAIR, width=3)
            c.arrow((x + 0.45, y + 0.8), (x + 0.45, y + 1.5), width=1.3, both=True)
        else:
            y = 3.3
            pipe(c, [(x, 4.3), (x, y)], 0.45)
            pipe(c, [(x + 1.0, y), (x + 1.0, 3.6), (x + 1.12, 3.9), (x + 1.4, 4.0), (x + 1.85, 4.0)], 0.45)
            pipe(c, [(x, 2.75), (x, 2.55), *((x + 0.5 + 0.5 * math.cos(math.radians(a)), 2.5 + 0.5 * math.sin(math.radians(a))) for a in range(190, 351, 10)), (x + 1.0, 2.55), (x + 1.0, 2.75)], 0.45)
            for u in (x, x + 1.0):
                c.arrow((u, 3.2), (u, 2.85), width=1.1)
            c.path([(x - 0.35, 1.5), (x - 0.15, 0.35), (x + 1.15, 0.35), (x + 1.35, 1.5)], color=IRON, width=1.6)
            c.path([(x - 0.24, 0.9), (x + 1.24, 0.9), (x + 1.13, 0.4), (x - 0.13, 0.4)], closed=True, color=None, fill=tint(WATER, 0.75))
