"""A1, Chapter 6, fig:act-space. One plus ion with its 61 nearest neighbours in 0.1 mol/L of salt, in space. The places are in
interactive/cloud-in-space/figure.js too: `python a1-06-cloud-in-space.py` prints them. Simulated."""

import math

import numpy as np
from _a1_06 import MINUS, PLUS, STRUT, chance, page, tint

from chb.figlib import FULL, figure

REACH = 4.95                             # nm: the ball that holds 61 ions in the mean


def draw(rng, n, sign):
    """n places of ions with this sign, by the chances round a plus ion, none nearer to another place than 0.3 nm."""
    out, top = [], chance(0.35, 0.1, sign) if sign < 0 else 1.0
    while len(out) < n:
        r, v = REACH * rng.random() ** (1 / 3), rng.normal(size=3)
        if r > 0.35 and rng.random() * top < chance(r, 0.1, sign):
            out.append(tuple(round(float(q), 2) for q in r * v / np.linalg.norm(v)))
    return out


RNG = np.random.default_rng(3)
IONS = [(*p, -1) for p in draw(RNG, 31, -1)] + [(*p, 1) for p in draw(RNG, 30, 1)]


def inside(r):
    """The minus ions and the plus ions within r nm."""
    near = [s for x, y, z, s in IONS if math.sqrt(x * x + y * y + z * z) <= r]
    return near.count(-1), near.count(1)


def turned(p, turn, tilt):
    a, b = math.radians(turn), math.radians(tilt)
    x, z = p[0] * math.cos(a) + p[2] * math.sin(a), p[2] * math.cos(a) - p[0] * math.sin(a)
    return x, p[1] * math.cos(b) - z * math.sin(b), p[1] * math.sin(b) + z * math.cos(b)


@figure("a1-06-cloud-in-space", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="One plus ion in the middle of a ball with 61 other ions, 31 minus and 30 plus, seen from two sides. An inner ball with a radius of 2 nm holds only a few of them.")
def space(c):
    page(c, FULL, 2.6)
    k = 0.56
    for x0, turn, tilt, words in ((3.3, 20, 15, "from one side"), (10.1, 110, 15, "after a quarter of a turn")):
        y0 = 3.55
        c.circle((x0, y0), k * REACH, n=120, color="muted", width=0.8, fill="#FAFAF9")
        c.circle((x0, y0), k * 2, n=90, color=MINUS, width=1.0, dash="dashed", fill="#EEF3FD")
        every = [(*turned(p, turn, tilt), p[3], math.hypot(*p[:3]) <= 2) for p in IONS] + [(0, 0, 9, 0, True)]
        for x, y, z, s, near in sorted(every, key=lambda q: q[2]):
            size = 0.16 * (1 + 0.45 * z / REACH)
            if s == 0:
                c.circle((x0, y0), 0.2, n=30, fill=PLUS, color="ink", width=1.0)
                c.segment((x0 - 0.1, y0), (x0 + 0.1, y0), color="white", width=1.3)
                c.segment((x0, y0 - 0.1), (x0, y0 + 0.1), color="white", width=1.3)
                continue
            ink, u, v = PLUS if s > 0 else MINUS, x0 + k * x, y0 + k * y
            c.circle((u, v), size, n=24, fill=tint(ink, 0.55 if near else 0.86), color=ink, width=1.1 if near else 0.6)
            c.segment((u - 0.5 * size, v), (u + 0.5 * size, v), color="ink" if near else ink, width=0.8)
            if s > 0:
                c.segment((u, v - 0.5 * size), (u, v + 0.5 * size), color="ink" if near else ink, width=0.8)
        c.text((x0, 0.35), STRUT + words, color="mutedtext")
    a, b = inside(2)
    c.text((6.7, 6.15), STRUT + "within 2 nm:", color="ink")
    c.text((6.7, 5.7), STRUT + f"{a} minus, {b} plus")
    print("space", a, b, [(r, inside(r)) for r in (1, 2, 3, 4, 5)])


if __name__ == "__main__":
    print("[" + ",".join(f"[{x:g},{y:g},{z:g},{s}]" for x, y, z, s in IONS) + "]")
