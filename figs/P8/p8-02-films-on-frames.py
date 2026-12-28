"""Four frames and their films. The film between two rings is a catenoid, r = a cosh(z/a), solved for its rings; the cube is a
simple drawing of the film with a small square in the middle."""

import math

from _p8 import EDGE, METAL, STRUT, WATER, page, tint

from chb.figlib import BACK, FILL, FULL, MARK, figure

COLOURS = "real"
RING, HALF = 1.0, 0.45
lo, hi = 0.6, 1.0
for _ in range(60):  # the wide one of the two solutions
    a = (lo + hi) / 2
    lo, hi = (a, hi) if a * math.cosh(HALF / a) < RING else (lo, a)
WAIST = (lo + hi) / 2
assert abs(WAIST * math.cosh(HALF / WAIST) - RING) < 1e-9 and 0.85 < WAIST < 0.9


def ellipse(x, y, r, k=0.26, n=72):
    return [(x + r * math.cos(2 * math.pi * i / n), y + k * r * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]


@figure("p8-02-films-on-frames", size=(FULL, 2.4), kind="drawing",
        alt="Four frames of wire. A flat ring with a flat film. A bent ring with a saddle. Two rings above each other with a film "
            "between them that has a narrower waist. A cube of wire, whose films run from the twelve edges to a small square in "
            "the middle.")
def frames(c):
    page(c, FULL, 2.4)
    y = 3.2
    # flat ring
    c.path(ellipse(1.75, y, 1.3), closed=True, color=METAL, width=2.8, fill=tint(WATER, 0.65))
    c.segment((1.75, y - 0.34), (1.75, y - 1.5), color=METAL, width=2.8)
    # saddle
    run = [(5.05 + 1.3 * math.cos(t), y + 0.34 * math.sin(t) + 0.42 * math.cos(2 * t)) for t in [2 * math.pi * i / 72 for i in range(73)]]
    c.path(run, closed=True, color=METAL, width=2.8, fill=tint(WATER, 0.65))
    for k in (-0.6, -0.3, 0, 0.3, 0.6):
        w = math.sqrt(1 - k * k)
        c.path([(5.05 + 1.3 * k, y + 0.34 * u * w + 0.42 * (k * k - (u * w) ** 2)) for u in [-1 + i / 10 for i in range(21)]], color=EDGE, width=0.5)
    c.segment((5.05, y - 0.76), (5.05, y - 1.5), color=METAL, width=2.8)
    # two rings
    s, x = 1.25, 8.35
    side = [(s * WAIST * math.cosh(z / WAIST), s * z * 2.0) for z in [HALF * (-1 + i / 15) for i in range(31)]]
    c.path([(x + r, y + z) for r, z in side] + [(x - r, y + z) for r, z in reversed(side)], closed=True, color=None, fill=tint(WATER, 0.65), layer=BACK)
    for k in (1, -1):
        c.path([(x + k * r, y + z) for r, z in side], color=EDGE, width=1.2)
    c.path(ellipse(x, y + s * HALF * 2, s), closed=True, color=METAL, width=2.8, fill=tint(WATER, 0.88), layer=FILL)
    e = ellipse(x, y - s * HALF * 2, s)
    c.path(e[:37], color=METAL, width=1.2, dash="dotted")
    c.path(e[36:], color=METAL, width=2.8)
    # cube
    x = 11.7
    put = lambda p, m=1.0: (x + 0.92 * m * p[0] + 0.36 * m * p[1] - 0.05, y + 0.92 * m * p[2] + 0.28 * m * p[1])  # noqa: E731
    corner = [(i, j, k) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    small = 0.22
    inner = {p: put((p[0] * small, 0, p[2] * small)) for p in corner}
    for p in corner:
        for q in corner:
            if p < q and sum(abs(u - v) for u, v in zip(p, q, strict=True)) == 2:
                c.path([put(p), put(q), inner[q], inner[p]], closed=True, color=EDGE, width=0.5, fill=tint(WATER, 0.8), layer=BACK)
                c.segment(put(p), put(q), color=METAL, width=2.4 if -1 in (p[1], q[1]) else 1.6)
    c.path([inner[(-1, -1, -1)], inner[(1, -1, -1)], inner[(1, -1, 1)], inner[(-1, -1, 1)]], closed=True, color=EDGE, width=1.2, fill=tint(WATER, 0.45), layer=MARK)
    for p in corner:
        c.segment(put(p), inner[p], color=EDGE, width=0.9, layer=MARK)
    for x, words in ((1.75, "flat ring"), (5.05, "bent ring"), (8.35, "two rings"), (11.7, "cube")):
        c.text((x, 0.7), STRUT + words)
