"""P1, Chapter 13, fig:gas-smell-is-slow. Simulated: the way of one molecule of air through 400 hits, seen from one side."""

import math

import numpy as np
from _p1_13 import AIR, PUSH

from chb.figlib import FULL, figure

# US Standard Atmosphere 1976, Table II, sea level, 15 degrees Celsius
FREE, OFTEN, SPEED = 6.6332e-8, 6.9189e9, 458.94        # m between two hits, hits in 1 s, m/s in the mean
SIZE = 3.65e-10                                         # m, page 4: the diameter for a hit
assert abs(FREE * OFTEN / SPEED - 1) < 1e-4
assert abs(1 / (math.sqrt(2) * math.pi * 2.5470e25 * SIZE ** 2) / FREE - 1) < 1e-3
HITS, SEED = 400, 29
assert round(math.sqrt(HITS) * FREE * 1e6, 1) == 1.3 and round(HITS * FREE * 1e6, 1) == 26.5
DAYS = (5 / FREE) ** 2 / OFTEN / 86400                  # to come 5 m far, with equal steps
assert 9 < DAYS < 10


def walk(rng, n=HITS):
    """The corners of the way in micrometres: a new direction after each hit, and lengths with the mean FREE."""
    d = rng.normal(size=(n, 3))
    d *= (rng.exponential(FREE * 1e6, n) / np.sqrt((d * d).sum(1)))[:, None]
    return np.vstack([np.zeros(3), np.cumsum(d, axis=0)])


# many walks: the mean square of the distance is 2 n FREE^2 when the lengths have a spread
_rng = np.random.default_rng(3)
_far = np.mean([(walk(_rng)[-1] ** 2).sum() for _ in range(3000)])
assert abs(_far / (2 * HITS * (FREE * 1e6) ** 2) - 1) < 0.06


def turned(way):
    """The same way, seen from a side where the arrow from its start to its end lies level and in the page."""
    a = way[-1] / np.linalg.norm(way[-1])
    b = np.cross([0, 0, 1.0], a)
    b /= np.linalg.norm(b)
    return np.stack([way @ a, way @ b], axis=1)


WAY = turned(walk(np.random.default_rng(SEED)))
FAR = float(WAY[-1][0])                                 # micrometres from the start to the end
assert abs(WAY[-1][1]) < 1e-9 and round(FAR, 1) == 1.5


@figure("p1-13-smell-is-slow", size=(FULL, 2.7), kind="drawing",
        alt="The way of one molecule through 400 hits, a tangled line in all directions. An arrow from its start to its "
            "end is short beside the whole length of the line. A bar shows half a micrometre.")
def smell_is_slow(c):
    p = [(float(a), float(b)) for a, b in WAY]
    c.path(p, color=AIR, width=0.55)
    c.arrow(p[0], p[-1], color=PUSH, width=2.0)
    for q in (p[0], p[-1]):
        c.point(q, color=PUSH, r=2.4)
    xs, ys = [a for a, _ in p], [b for _, b in p]
    low = min(ys) - 0.12
    c.segment((min(xs), low), (min(xs) + 0.5, low), width=1.6)
    c.text((min(xs) + 0.55, low), "0.5 µm", pos="right", size="footnotesize")
    c.view(min(xs) - 0.05, max(xs) + 0.05, low - 0.08, max(ys) + 0.05)
