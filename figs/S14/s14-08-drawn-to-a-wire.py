"""S14, Chapter 8, fig:met-drawn-to-a-wire. A bar of small crystals goes through a hole; the crystals keep their area and become long."""

import numpy as np
from _s14_08 import COPPER, MARK, STEEL, STRUT, page, tint

from chb.figlib import FULL, figure

A, B, H0, H1, MID = 5.0, 6.6, 2.5, 0.95, 3.2                       # the hole from A to B, the two heights, the middle line


def high(x):
    return np.interp(x, (A, B), (H0, H1))


XS = np.linspace(0.3, 13.6, 2000)
SS = np.concatenate([[0.0], np.cumsum(high(XS[:-1]) / H0 * np.diff(XS))])   # the length of the old bar that lies left of x


def put(s, v):
    x = np.interp(s, SS, XS)
    return x, MID + v * high(x)


def line(p, q, n=16):
    return [put(p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t) for t in np.linspace(0, 1, n)]


@figure("s14-08-drawn-to-a-wire", size=(FULL, 2.3), kind="drawing",
        alt="A thick bar with a net of small crystals goes from the left into a hole in a hard block. On the right a thinner wire comes out, and its crystals are long and thin. "
            "An arrow at the right end pulls.")
def drawn_to_a_wire(c):
    page(c, FULL, 2.3)
    rng = np.random.default_rng(8)
    rows, wide = 4, 0.82
    end = np.interp(12.2, XS, SS)
    n = int(end / wide) + 1
    shift = rng.uniform(-0.07, 0.07, (rows + 1, 2 * n + 3))
    side = rng.uniform(-0.14, 0.14, (rows + 1, 2 * n + 3))

    def node(i, m):
        """The m-th corner on the line between two rows of crystals; the corners stand half a crystal apart."""
        edge = i in (0, rows)
        return float(np.clip(0.5 * wide * m + side[i, m], 0, end)), -0.5 + i / rows + (0 if edge else shift[i, m])

    colours = [tint(COPPER, k) for k in (0.0, 0.25, 0.5, 0.7)]
    for i in range(rows):
        for j in range(-1, n + 1):
            m = 2 * j + i % 2
            ks = [max(0, min(2 * n + 2, m + t)) for t in (0, 1, 2)]
            low, top = [node(i, t) for t in ks], [node(i + 1, t) for t in ks]
            if low[0][0] >= end and top[0][0] >= end or low[2][0] <= 0 and top[2][0] <= 0:
                continue
            ring = low + top[::-1]
            pts = [q for a, b in zip(ring, ring[1:] + ring[:1], strict=True) for q in line(a, b)[:-1]]
            c.path(pts, closed=True, fill=colours[int(rng.integers(4))], color="#8A4B1F", width=0.6)
    for s in (-1, 1):
        c.polygon([(A, MID + s * H0 / 2), (B, MID + s * H1 / 2), (B + 0.25, MID + s * H1 / 2), (B + 0.25, MID + s * 2.0), (A, MID + s * 2.0)], fill=STEEL, color="ink", width=0.8)
    c.arrow((12.35, MID), (13.35, MID), color=MARK, width=2.4)
    c.text((2.6, 0.45), STRUT + "thick bar")
    c.text((5.95, 0.45), STRUT + "hole in a hard block")
    c.text((10.6, 0.45), STRUT + "wire")
    c.text((12.85, MID + 0.45), STRUT + "pull", color=MARK)
