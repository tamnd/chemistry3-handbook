"""P2, Chapter 4, fig:why-residual-entropy. The places of the hydrogen atoms in ice, on a flat net."""

import itertools
import math

from _p2_04 import WATER

from chb.figlib import FULL, figure, tint

SIX = [near for near in itertools.product((1, 0), repeat=4) if sum(near) == 2]
assert len(SIX) == 6 and 4 * 6 / 16 == 1.5
OXY, HYD = "#B91C1C", "#475569"
STEP = ((1, 0), (0, 1), (-1, 0), (0, -1))


def oxygen(c, x, y, r=0.2):
    c.circle((x, y), r, fill=tint(OXY, 0.35), color=OXY, width=0.8)


def hydrogen(c, x, y, r=0.1):
    c.circle((x, y), r, fill="white", color=HYD, width=0.9)


def net(c, n=4):
    """A net of n by n molecules. right[j][i] says that the atom on the line to the right of place (i-1, j) sits near its
    left end; up[i][j] is the same for the lines that go up. Each oxygen atom must have two atoms near it."""
    right = [[j % 2 == 0] * (n + 1) for j in range(n)]
    up = [[i in (0, 3)] * (n + 1) for i in range(n)]
    for i, j in ((1, 0), (2, 2)):                       # turn the atoms of a small ring round, where they all point one way
        ring = (right[j][i + 1], up[i + 1][j + 1], not right[j + 1][i + 1], not up[i][j + 1])
        if len(set(ring)) == 1:
            right[j][i + 1] ^= True
            up[i + 1][j + 1] ^= True
            right[j + 1][i + 1] ^= True
            up[i][j + 1] ^= True
    for i in range(n):
        for j in range(n):
            near = right[j][i + 1] + (not right[j][i]) + up[i][j + 1] + (not up[i][j])
            assert near == 2, (i, j, near)
    for k in range(n):
        for i in range(n + 1):
            for flat in (True, False):
                a, b = (i - 1, k) if flat else (k, i - 1), (i, k) if flat else (k, i)
                p0, p1 = [(max(-0.6, min(n - 0.4, u)), max(-0.6, min(n - 0.4, v))) for u, v in (a, b)]
                c.segment(p0, p1, color="muted", width=0.8)
                s = 0.34 if (right[k][i] if flat else up[k][i]) else 0.66
                x, y = a[0] + s * (b[0] - a[0]), a[1] + s * (b[1] - a[1])
                if -0.6 < x < n - 0.4 and -0.6 < y < n - 0.4:
                    hydrogen(c, x, y)
    for i in range(n):
        for j in range(n):
            oxygen(c, i, j)


@figure("p2-04-residual-entropy", size=(FULL, 2.6), panels=2, kind="crystal",
        alt="Left: a flat net of 16 water molecules in ice. A line joins each oxygen atom to its four neighbours, and on each line "
            "sits one hydrogen atom, nearer to one end than to the other. Each oxygen atom has two near hydrogen atoms. "
            "Right: the six ways to choose the two near atoms for one oxygen atom.")
def residual(a, b):
    a.view(-0.8, 3.8, -0.8, 3.8)
    net(a)
    a.caption = "a piece of ice, drawn flat"
    b.view(-0.9, 5.3, -0.9, 3.3)
    for k, near in enumerate(SIX):
        x, y = 0.2 + 2.0 * (k % 3), 2.3 - 2.2 * (k // 3)
        for (dx, dy), is_near in zip(STEP, near, strict=True):
            b.segment((x, y), (x + 0.85 * dx, y + 0.85 * dy), color="muted", width=0.8)
            s = 0.36 if is_near else 0.68
            hydrogen(b, x + s * dx, y + s * dy)
        oxygen(b, x, y)
    b.caption = "six ways for one oxygen atom"


assert math.isclose((4 * 6 / 16) ** 2, 2.25) and WATER
