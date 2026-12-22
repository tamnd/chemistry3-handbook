"""Shared by the figures of F1, Section 9.6 and the problems: chains and rings of equal levels, and bars for an arrow."""

import math

import numpy as np

from _f1_09 import FIRST, SECOND


def chain(n, ring=False):
    """The table of n equal levels in a row, in units of the coupling; ring joins the ends."""
    m = np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
    if ring:
        m[0, -1] = m[-1, 0] = 1
    return m


def solve(m):
    """The eigenvalues, the largest first, and the arrows as columns with a plus at the first place."""
    w, v = np.linalg.eigh(m)
    w, v = w[::-1], v[:, ::-1]
    return w, v * np.where(v[0] < 0, -1, 1)


for n in range(1, 13):
    assert np.allclose(solve(chain(n))[0], [2 * math.cos(j * math.pi / (n + 1)) for j in range(1, n + 1)])
for n in (2, 3, 4):                                    # each arrow is a sine curve that is zero one step outside
    for j in range(1, n + 1):
        s = np.array([math.sin(j * k * math.pi / (n + 1)) for k in range(1, n + 1)])
        assert np.allclose(solve(chain(n))[1][:, j - 1], s / np.linalg.norm(s))
assert np.array_equal(np.round(solve(chain(4))[0], 3), (1.618, 0.618, -0.618, -1.618)) and round(2 * (1.618 + 0.618), 3) == 4.472
assert [round(4 * math.cos(n / 2 * math.pi / (n + 1)), 2) for n in (2, 4, 6)] == [2.0, 1.24, 0.89]
E3 = solve(chain(3))[1]
assert np.allclose(E3 @ (E3.T @ (1, 0, 0)), (1, 0, 0)) and np.allclose((E3.T @ (1, 0, 0)) ** 2, (0.25, 0.5, 0.25))


def bars(c, x, y, v, step=0.34, high=0.42, width=0.1):
    """The numbers of an arrow as bars, up in blue and down in red-brown, on a thin line with its middle at (x, y)."""
    a = step * (len(v) - 1) / 2
    c.path([(x - a - 0.15, y), (x + a + 0.15, y)], color="muted", width=0.7)
    for i, u in enumerate(v):
        p = x - a + i * step
        if abs(u) < 1e-6:
            c.circle((p, y), 0.05, color="muted", fill="white", width=0.8)
        else:
            k = FIRST if u > 0 else SECOND
            c.path([(p - width, y), (p + width, y), (p + width, y + u * high), (p - width, y + u * high)], closed=True, color=k, fill=k, width=0.4)


def electrons(c, x, y, n):
    """n electrons on a level line at (x, y): an arrow up, then an arrow down."""
    for s, d in (((-0.12, 1), (0.12, -1)) if n == 2 else ((0, 1),)) if n else ():
        c.arrow((x + s, y - 0.24 * d), (x + s, y + 0.24 * d), color="ink", width=1.1)
