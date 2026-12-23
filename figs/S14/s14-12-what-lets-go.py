"""S14, Chapter 12, fig:des-what-lets-go. The four structures before and after they melt."""

import math

import numpy as np
from _s14_12 import COLOUR, FILL, GIANT, KINDS, METALLIC, MINUS, MOLECULAR, PLUS, page, tint
from _s14_02 import ion

from chb.figlib import FULL, figure

WORDS = {"molecular": ("small molecules", "weak pulls"), "ionic": ("ions", "ions in turn"), "metallic": ("metal", "cores in rows"), "giant": ("one net", "strong bonds")}
D = 0.62


def shaken(points, by, seed):
    """The places after melting: each one moved by chance, but not closer than 0.44 to another."""
    rng = np.random.default_rng(seed)
    out = [np.array(p, float) for p in points]
    for _ in range(400):
        k = rng.integers(len(out))
        q = np.array(points[k]) + rng.uniform(-by, by, 2)
        if all(math.dist(q, p) > 0.47 for m, p in enumerate(out) if m != k):
            out[k] = q
    return [tuple(p) for p in out]


def molecule(c, p, turn, colour=MOLECULAR):
    u = (0.13 * math.cos(math.radians(turn)), 0.13 * math.sin(math.radians(turn)))
    c.segment((p[0] - u[0], p[1] - u[1]), (p[0] + u[0], p[1] + u[1]), color=colour, width=2.4)
    for s in (-1, 1):
        c.circle((p[0] + s * u[0], p[1] + s * u[1]), 0.125, color="white", width=0.4, fill=colour)


@figure("s14-12-what-lets-go", size=(FULL, 2.9), kind="particles",
        alt="Four columns, above solid and below melted. Small molecules: pairs of balls in rows, then the same pairs in disorder, all whole. Ions: plus and minus in turn, then mixed. "
            "Metal: cores in rows on a green ground, then in disorder on the same ground. One net: balls joined by lines, then many of the lines are broken.")
def what_lets_go(c):
    page(c, FULL, 2.9)
    rng = np.random.default_rng(12)
    for k, kind in enumerate(KINDS):
        x0 = 1.55 + 3.1 * k
        colour = COLOUR[kind]
        for melted in (0, 1):
            y0 = 4.05 - 2.95 * melted + 0.25
            at = [(x0 + D * i, y0 + D * j) for j in range(4) for i in range(4)]
            c.rounded_rect(x0 - 0.42, y0 - 0.42, x0 + 3 * D + 0.42, y0 + 3 * D + 0.42, 0.12, color=tint(colour, 0.5), width=0.8, fill=tint(METALLIC, 0.84) if kind == "metallic" else "white", layer=FILL)
            to = shaken(at, 0.15 if kind == "molecular" else 0.2, 7 + k) if melted else at
            if kind == "molecular":
                for m, p in enumerate(to):
                    molecule(c, p, rng.uniform(0, 180) if melted else (45 if (m // 4 + m % 4) % 2 else 135))
            elif kind == "ionic":
                for m, p in enumerate(to):
                    ion(c, *p, (m // 4 + m % 4) % 2 == 0, 0.2 if (m // 4 + m % 4) % 2 == 0 else 0.24)
            elif kind == "metallic":
                for p in to:
                    c.circle(p, 0.2, color="white", width=0.4, fill=PLUS)
                    for a, b in (((-0.09, 0), (0.09, 0)), ((0, -0.09), (0, 0.09))):
                        c.segment((p[0] + a[0], p[1] + a[1]), (p[0] + b[0], p[1] + b[1]), color="white", width=1.1)
            else:
                for m in range(16):
                    for n in ([m + 1] if m % 4 < 3 else []) + ([m + 4] if m < 12 else []):
                        p, q = np.array(to[m]), np.array(to[n])
                        if melted and rng.uniform() < 0.45:
                            c.segment(tuple(p), tuple(p + 0.36 * (q - p)), color="#BE123C", width=1.6)
                            c.segment(tuple(q), tuple(q + 0.36 * (p - q)), color="#BE123C", width=1.6)
                        else:
                            c.segment(tuple(p), tuple(q), color=GIANT, width=1.8)
                for p in to:
                    c.circle(p, 0.14, color="white", width=0.4, fill=GIANT)
        c.text((x0 + 1.5 * D, 6.95), r"\strut " + WORDS[kind][0], pos="center", color=colour)
        c.text((x0 + 1.5 * D, 0.4), r"\strut " + WORDS[kind][1], pos="center", size="small")
    for y, words in ((5.23, "solid"), (2.28, "melted"), (0.4, "let go:")):
        c.text((0.08, y), r"\strut " + words, pos="right", gap=0, size="small")
