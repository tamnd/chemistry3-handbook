"""Shared by the figures of P1, Chapter 11: the balloons, the steps downhill of points on a ball, and the numbers of the text.

The points start at places drawn by chance with a fixed seed. Each of them then moves a little in the direction of the push
of the others, and stays on the ball. The end is compared with the known best energies of the problem of Thomson.
"""

import math

import numpy as np

from chb.figlib import domains, models, tint

MARK = "#0F6868"                                            # a line or a word that is not a thing
BALLOON = ("#C8553D", "#E0A33A", "#3F7CAC", "#6A994E", "#8D6A9F", "#B0B7BD")
BEST = {2: 0.5, 3: 1.7321, 4: 3.6742, 5: 6.4747, 6: 9.9853}     # the sum of 1/r on a ball of radius 1


def downhill(start, steps, size=0.12):
    """The places after each of the steps, the start first."""
    p = np.asarray(start, float)
    p = p / np.linalg.norm(p, axis=1, keepdims=True)
    way = [p]
    for _ in range(steps):
        d = p[:, None] - p[None]
        r = np.linalg.norm(d, axis=2)
        np.fill_diagonal(r, np.inf)
        push = (d / r[..., None] ** 3).sum(axis=1)
        push -= (push * p).sum(axis=1, keepdims=True) * p          # only along the ball
        p = p + size * push
        p = p / np.linalg.norm(p, axis=1, keepdims=True)
        way.append(p)
    return way


for _n, _e in BEST.items():
    _end = downhill(np.random.default_rng(1).normal(size=(_n, 3)), 4000)[-1]
    assert abs(domains.energy(_end) - _e) < 6e-5 and abs(domains.energy(domains.directions(_n)[0]) - _e) < 6e-5

# The numbers of the text and of the answers.
_t = [(1, 0, 0), (-1, 0, 0), (0, 1, 0)]
_square = [(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)]
assert round(domains.energy(_t), 3) == 1.914 and round(domains.energy(_square), 4) == 3.8284
IDEAL = math.degrees(math.acos(-1 / 3))
assert round(IDEAL, 2) == 109.47


def balloon(c, direction, view, colour, length=1.75, width=0.7, start=0.12):
    """A balloon that is tied at the point 0, as a piece for `paint`: its depth and the function that draws it."""
    d = np.asarray(direction, float)
    d = d / np.linalg.norm(d)
    tip = models._place(start * d, **view)[0]
    mid, z, f = models._place((length - width) * d, **view)
    r = view["scale"] * f * width

    def draw():
        edge = domains.outline(tip, mid, r)
        c.path(edge, closed=True, fill=tint(colour, 0.25), color=None)
        c.path(edge, closed=True, color="ink", width=0.8)
        c.circle(mid + r * np.array([-0.38, 0.42]), 0.2 * r, n=30, fill="white", color=None)

    return z, draw


def balloons(c, directions, turn=20.0, tilt=12.0, scale=0.8, at=(0.0, 0.0), **shape):
    """Balloons of one size that are tied at one point."""
    view = {"turn": turn, "tilt": tilt, "at": at, "scale": scale}
    parts = [balloon(c, d, view, BALLOON[k % len(BALLOON)], **shape) for k, d in enumerate(directions)]
    knot = models._place(np.zeros(3), **view)
    parts.append((knot[1], lambda: c.circle(knot[0], 0.07, n=24, fill="ink", color=None)))
    c.fixed = 1.0
    for _, draw in sorted(parts, key=lambda p: p[0]):
        draw()
