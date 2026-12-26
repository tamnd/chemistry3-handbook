"""F7, Chapter 6, fig:chr-ways. A drum, a swing and a cloud, each beside its picture in a mirror."""

import math

import numpy as np
from _f7 import MIRROR, page
from _f7_06 import DARK, PAPER, tint

from chb.figlib import FULL, figure

BUMPS = [(-0.62, -0.05, 0.34), (-0.25, 0.22, 0.38), (0.22, 0.2, 0.4), (0.62, -0.05, 0.33), (0.2, -0.2, 0.36), (-0.25, -0.2, 0.36)]


def drum(c, x, y, f):
    t = np.linspace(0, 2 * math.pi, 49)
    c.path([(x - 0.72, y + 0.45), (x - 0.72, y - 0.55), *[(x + 0.72 * math.cos(a), y - 0.55 + 0.2 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 25)], (x + 0.72, y + 0.45)],
           closed=True, color=DARK, fill=tint("#B91C1C", 0.55), width=1.2)
    c.path([(x + 0.72 * math.cos(a), y + 0.45 + 0.2 * math.sin(a)) for a in t], closed=True, color=DARK, fill="white", width=1.2)
    for s in (-1, 1):
        c.segment((x + s * 0.6, y + 0.33), (x + s * 0.3, y - 0.72), color=DARK, width=0.8)
        c.segment((x, y + 0.25), (x + s * 0.3, y - 0.72), color=DARK, width=0.8)
    assert f in (1, -1)


def swing(c, x, y, f):
    for s in (-1, 1):
        c.segment((x, y + 0.95), (x + 0.78 * s, y - 0.8), color=DARK, width=1.8)
    seat = (x - 0.6 * f, y - 0.42)
    c.segment((x, y + 0.95), seat, color=DARK, width=0.9)
    c.segment((seat[0] - 0.24, seat[1] - 0.1 * f), (seat[0] + 0.24, seat[1] + 0.1 * f), color="#1D4ED8", width=3.0)
    c.circle((x, y + 0.95), 0.06, fill=DARK, color=None)


def cloud(c, x, y, f):
    for a, b, r in BUMPS:
        c.circle((x + a, y + b), r + 0.03, color=DARK, fill=DARK, width=1.2)
    for a, b, r in BUMPS:
        c.circle((x + a, y + b), r, color=None, fill=PAPER)
    for a, b, r in BUMPS:  # the part of each circle that lies below the slanted line
        dark = [p for p in ((a + r * math.cos(t), b + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 181)) if f * p[0] + 1.6 * p[1] < -0.12]
        if len(dark) > 2:
            middle = math.atan2(-1.6, -f)
            dark.sort(key=lambda p: (math.atan2(p[1] - b, p[0] - a) - middle + math.pi) % (2 * math.pi))
            c.path([(x + p, y + q) for p, q in dark], closed=True, color=None, fill=tint("#475569", 0.25))


@figure("f7-06-ways-to-behave", size=(FULL, 2.0), kind="drawing",
        alt="Three pairs of pictures, each with a broken orange mirror line between them. A round drum looks the same in the mirror, with the words as before. A swing hangs to the left, and in the mirror to the right, with the words the opposite. A cloud is dark at the lower left and light above a slanted line, and in the mirror it is dark at the lower right, with the words something else.")
def ways(c):
    page(c, FULL, 2.0)
    for k, (draw, words) in enumerate(((drum, "as before"), (swing, "the opposite"), (cloud, "something else"))):
        x = 2.25 + 4.48 * k
        c.segment((x, 1.35), (x, 4.75), color=MIRROR, width=1.4, dash="dashed")
        draw(c, x - 1.08, 3.0, 1)
        draw(c, x + 1.08, 3.0, -1)
        c.text((x, 0.7), words)
