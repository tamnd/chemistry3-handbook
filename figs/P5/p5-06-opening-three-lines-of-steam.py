"""P5, Chapter 6, fig:nmd-opening. Three bands of steam: measured places and strengths, calculated fine lines."""

import math

import numpy as np
from _p5 import SHAKE, page, says
from _p5_06 import FOUND, Axis

from chb.figlib import figure

A, B, C = 27.877, 14.512, 9.285          # the three turning constants of water in the lowest state, cm-1 (nistgeometry2022)
HEAT, TOP, WIDE = 0.6950348 * 298.15, 14, 5.0


def three_j(j, k, q, i):
    """The symbol of Wigner (j 1 i; k q -(k+q))."""
    m = -(k + q)
    if abs(m) > i or not abs(j - 1) <= i <= j + 1:
        return 0.0
    f = math.factorial
    front = math.sqrt(f(j + 1 - i) * f(j - 1 + i) * f(1 - j + i) / f(j + i + 2)
                      * f(j + k) * f(j - k) * f(1 + q) * f(1 - q) * f(i + m) * f(i - m))
    total = 0.0
    for t in range(0, 2 * j + 3):
        parts = (i - 1 + t + k, i - j + t - q, j + 1 - i - t, j - t - k, 1 - t + q)
        if min(parts) >= 0:
            total += (-1) ** t / math.prod([f(t)] + [f(p) for p in parts])
    return (-1) ** (j - 1 - m) * front * total


def states(j):
    """Energies and shapes of the stiff molecule for one J. The long axis is a, and b is the middle line of water."""
    n = 2 * j + 1
    h = np.zeros((n, n))
    for x in range(n):
        k = x - j
        h[x, x] = (B + C) / 2 * (j * (j + 1) - k * k) + A * k * k
        if x + 2 < n:
            h[x, x + 2] = h[x + 2, x] = (B - C) / 4 * math.sqrt((j * (j + 1) - k * (k + 1)) * (j * (j + 1) - (k + 1) * (k + 2)))
    # a small push that keeps the two kinds of a pair apart
    flip = np.array([[(-1) ** j if x + y == n - 1 else 0 for y in range(n)] for x in range(n)], float)
    e, v = np.linalg.eigh(h + 1e-6 * flip)
    kind = [round(float(v[:, s] @ flip @ v[:, s])) for s in range(n)]
    return e, v, kind


LEVELS = [states(j) for j in range(TOP + 1)]
WEIGHT = {1: 1, -1: 3}
CROWD = sum(WEIGHT[k] * (2 * j + 1) * math.exp(-e / HEAT) for j, (es, _, ks) in enumerate(LEVELS) for e, k in zip(es, ks, strict=True))


def table(j, i, way):
    """How the dipole joins the shapes of J and of J'. way is the axis of the changing dipole."""
    t = np.zeros((2 * i + 1, 2 * j + 1))
    for x in range(2 * j + 1):
        for q, share in (((0, 1.0),) if way == "a" else ((-1, 1 / math.sqrt(2)), (1, -1 / math.sqrt(2)))):
            y = x - j + q + i
            if 0 <= y <= 2 * i:
                t[y, x] += (-1) ** (x - j + q) * share * three_j(j, x - j, q, i)
    return t


def lines(way):
    """(shift, share) of all lines of a band; the shares together are 1 for strong bands."""
    out = []
    for j in range(TOP + 1):
        for i in range(max(0, j - 1), min(TOP, j + 1) + 1):
            e, v, kind = LEVELS[j]
            f, w, _ = LEVELS[i]
            s = (2 * j + 1) * (2 * i + 1) * (w.T @ table(j, i, way) @ v) ** 2
            for x in range(len(e)):
                for y in range(len(f)):
                    if s[y, x] > 1e-6:
                        out.append((f[y] - e[x], WEIGHT[kind[x]] * s[y, x] * math.exp(-e[x] / HEAT) / CROWD))
    return out


GRID = np.arange(1200.0, 4000.1, 1.0)


def spectrum():
    y = np.zeros(len(GRID))
    for place, strength, way in ((FOUND["H2O"][0], 62.5, "b"), (FOUND["H2O"][1], 2.9, "b"), (FOUND["H2O"][2], 41.7, "a")):
        band = lines(way)
        assert abs(sum(s for _, s in band) - 1) < 0.02
        for shift, share in band:
            y += strength * share * (WIDE / 2 / math.pi) / ((GRID - place - shift) ** 2 + WIDE**2 / 4)
    return y


@figure("p5-06-opening-three-lines-of-steam", size=(5.3, 2.35), kind="graph",
        alt="How strongly steam takes infrared light, from 4000 on the left to 1200 on the right. Two crowds of lines overlap between 3500 and 3950, and a third crowd stands around 1595. "
            "Three marks under the curve show the measured places 3756, 3657 and 1595. The mark at 3657 has only a weak crowd of its own.")
def steam(c):
    page(c, 5.3, 2.35)
    a = Axis(c, 0.5, 13.0, 4000, 1200, 1.45)
    y = spectrum()
    a.draw(range(1500, 4000, 500), at=6.75)
    c.path([(a(x), 1.45 + 3.5 * h / y.max()) for x, h in zip(GRID, y, strict=True)], color=SHAKE, width=0.8)
    for place, up, side in ((3755.79, 5.05, "right"), (3656.65, 4.35, "right"), (1594.59, 5.05, "right")):
        c.segment((a(place), 1.45), (a(place), up), color="ink", width=0.9, dash="dashed")
        c.text((a(place), up), rf"\strut {place:.0f}", pos=side, gap=3)
    c.text((0.5, 5.6), r"\strut light taken by steam $\rightarrow$ more upward", pos="right", size="small", gap=0)
    says(c, 13.2, 5.6, "measured places, calculated fine lines")
