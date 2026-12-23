"""A block of ice with its puddle, for all pictures of S2. Chapter 2 made it, and the other chapters copy this file without a change.

The unit is half the width of the block at the start. The block at the start is 2 units wide and 1.4 units high, as the block of the
labs (6.5 cm wide and 4.5 cm high). `melted` goes from 0 (no water) to 1 (only a puddle) and is the part of the ice that is water now.
The ice that is left has the right size: its width goes with the cube root of what is left. The puddle is flat."""

import numpy as np
from _s2 import MATERIALS, WATER_EDGE, pool, rim, spline

ICE, ICE_LINE, CRACK = MATERIALS["ice"]
TOP, SIDE = "#EFF9FE", "#B9DFF1"


def _hull(p):
    """The convex hull of points in the plane, anticlockwise."""
    p = sorted(map(tuple, np.round(p, 6)))

    def half(q):
        out = []
        for r in q:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (r[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (r[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(r)
        return out[:-1]

    return np.array(half(p) + half(p[::-1]))


def _inside(p, q):
    """True when the point q is well inside the convex shape p."""
    m = p.mean(axis=0)
    e = m + 0.86 * (p - m)
    d = np.roll(e, -1, axis=0) - e
    return bool(np.all(d[:, 0] * (q[1] - e[:, 1]) - d[:, 1] * (q[0] - e[:, 0]) >= 0))


def _solid(kind, half, h, n):
    """Points on a rounded block and the part of it that each point is on: 0 the front, 1 the top, 2 the right side."""
    t = np.linspace(-np.pi / 2, np.pi / 2, 61)
    u = np.linspace(0, 2 * np.pi, 121)
    t, u = (q.ravel() for q in np.meshgrid(t, u))

    def e(f, m):
        return np.sign(f) * np.abs(f) ** (2 / m)

    m = 2.0 if kind == "cup" else n
    d = np.stack([e(np.cos(t), n) * e(np.cos(u), m), e(np.cos(t), n) * e(np.sin(u), m), e(np.sin(t), n)], axis=1)
    k = np.abs(d) ** (n - 1) * np.sign(d)                    # the way out of the block at each point
    if kind == "cup":
        out = np.hypot(d[:, 0], d[:, 1])
        k[:, 0], k[:, 1] = d[:, 0] * out ** (n - 2), d[:, 1] * out ** (n - 2)
        part = np.where(k[:, 2] > out ** (n - 1), 1, 0)
        d[:, :2] *= (1 + 0.1 * d[:, 2])[:, None]             # a cup is wider at the top
    else:
        part = np.argmax(np.stack([-k[:, 1], k[:, 2], k[:, 0]]), axis=0)
    x, y, z = half * d[:, 0], half * d[:, 1], h / 2 * (1 + d[:, 2])
    return np.stack([x + (0.36 if kind == "brick" else 0.0) * y, z + 0.3 * (y + half)], axis=1), part, k


def block(a, melted=0.0, kind="brick", h=1.4, puddle=None, cracks=True, wet=False):
    """A block of ice that stands on the line y = 0, seen a little from above. `kind` is "brick" (with corners) or "cup" (round, as it
    comes out of a plastic cup). `puddle` is the half width of the puddle; without it the puddle fits to `melted`, and 0 draws none."""
    left = max(0.0, 1.0 - melted) ** (1 / 3)
    w = puddle if puddle is not None else (0.0 if melted <= 0 else 1.05 + 0.75 * melted ** 0.5 if left else 1.8)
    if w:
        pool(a, rim(w, at=(0.0, 0.0)) + np.array((0.1, 0.16)), shine=left < 0.5)
    if left < 0.05:
        return
    n = 9.0 - 6.6 * min(1.0, 1.6 * melted) ** 0.6 if melted > 0 else 40.0
    p, part, k = _solid(kind, 0.92 * left, h * left, n)
    seen = (k[:, 2] > 0) & (part == 1), (part == 2) & (k[:, 0] > 0)
    a.shape(_hull(p), ICE, None)
    if kind == "brick":
        a.shape(_hull(p[seen[1]]), SIDE, None)
    a.shape(_hull(p[seen[0]]), TOP, None)
    edge, s = _hull(p), left
    if cracks:
        for q in ([(-0.62, 0.95), (-0.42, 0.72), (-0.5, 0.5), (-0.28, 0.3)], [(0.0, 0.62), (0.14, 0.42), (0.06, 0.22)], [(0.42, 0.85), (0.5, 0.62)]):
            q = [(s * (x - 0.1), s * y * h / 1.4) for x, y in q]
            if all(_inside(edge, r) for r in q):
                a.stroke(q, CRACK, 1.8)
        for x, y in ((-0.16, 0.88), (0.36, 0.26), (-0.66, 0.36), (0.2, 0.98), (-0.12, 0.16)):
            q = (s * (x - 0.1), s * y * h / 1.4)
            if _inside(edge, q):
                a.dot(q, 0.045 * s, CRACK, ICE_LINE, 0.6)
    a.shape(edge, "none", ICE_LINE, 1.4)
    if wet:                                                  # drops that run down
        for x, y in ((-0.6, 0.62), (-0.14, 0.42), (0.28, 0.66)):
            x, y = left * (x - 0.1), left * y * h / 1.4
            a.shape(spline([(x, y + 0.13), (x - 0.055, y), (x, y - 0.06), (x + 0.055, y)]), "#A9DBF2", WATER_EDGE, 0.9)
