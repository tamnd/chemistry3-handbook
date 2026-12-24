"""B1, Chapter 4, fig:pep-opening. A hair, a feather and a thread of silk, drawn after what a lens shows."""

import math

import numpy as np
from _b1 import STRUT, page
from chb.figlib import FULL, figure

COLOURS = "real"


def hair(c, x, y, long=3.9, wide=0.62):
    """A brown hair that lies slanted, with scales that lie over each other like tiles."""
    t = math.radians(62)
    d, n = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)])
    p = np.array([x, y]) - long / 2 * d
    c.polygon([p - wide * n, p + long * d - wide * n, p + long * d + wide * n, p + wide * n], fill="#8A5A34", color="#4A2E18", width=1.0)
    c.polygon([p + 0.18 * n, p + long * d + 0.18 * n, p + long * d + 0.42 * n, p + 0.42 * n], fill="#B07A4C", color=None)
    rng = np.random.default_rng(3)
    for k in range(1, 12):
        q = p + long * k / 12 * d
        w = np.linspace(-1, 1, 15)
        wave = 0.09 * np.sin(3 * w + rng.uniform(0, 6)) + 0.05 * rng.uniform(-1, 1)
        c.path([q + wide * a * n + (0.16 * (1 - a * a) + b) * d for a, b in zip(w, wave)], color="#4A2E18", width=0.9, smooth=True)


def feather(c, x, y):
    """A grey feather with its shaft and its barbs."""
    s = np.linspace(0, 1, 40)
    line = [(x - 1.15 + 2.3 * u, y - 1.95 + 3.9 * u ** 0.92) for u in s]
    left, right = [], []
    for u, p in zip(s, line):
        w = 0.0 if u < 0.2 else 0.78 * math.sin(math.pi * min(1, (u - 0.2) / 0.8) ** 0.75) + 0.02
        left.append((p[0] - 0.9 * w, p[1] + 0.62 * w))
        right.append((p[0] + 0.98 * w, p[1] - 0.12 * w))
    c.polygon([*left[8:], *right[8:][::-1]], fill="#C3CAD1", color=None)
    for k in range(8, 40):
        for e in (left, right):
            c.segment(line[k], e[k], color="#7B8794", width=0.7)
    for u, e in ((22, left), (30, right)):                                              # two places where the barbs have come apart
        p, q = np.array(line[u]), np.array(e[u])
        c.polygon([p, q + (0.03, 0.13), q + (0.05, -0.05)], fill="white", color=None)
    c.path(line, color="#5B4636", width=2.4)
    c.path(line[:9], color="#EDE3D3", width=1.4)


def silk(c, x, y):
    """A pale thread of silk: two smooth filaments side by side in their glue."""
    s = np.linspace(-1.9, 1.9, 30)
    line = np.array([(x + u, y + 0.75 * math.sin(1.6 * u) + 0.2 * u) for u in s])
    go = np.gradient(line, axis=0)
    n = np.stack([-go[:, 1], go[:, 0]], axis=1) / np.linalg.norm(go, axis=1, keepdims=True)
    c.polygon([*(line + 0.36 * n), *(line - 0.36 * n)[::-1]], fill="#EADFC2", color="#9C8F6E", width=1.0)
    for e in (0.16, -0.16):
        c.polygon([*(line + (e + 0.13) * n), *(line + (e - 0.13) * n)[::-1]], fill="#F8F2E0", color="#B8AA83", width=0.9)
        c.path(line + (e + 0.05) * n, color="#FFFFFF", width=1.8, smooth=True)


@figure("b1-04-opening-hair-and-silk", size=(FULL, 2.2), kind="drawing",
        alt="Three drawings beside each other. A brown hair with fine scales that lie over each other like tiles on a roof. A grey feather with a shaft and many fine barbs, two of which have come "
            "apart. A pale thread of silk, smooth and shining, made of two filaments side by side.")
def draw(c):
    page(c, FULL, 2.2)
    hair(c, 2.2, 3.0)
    feather(c, 6.7, 3.0)
    silk(c, 11.2, 3.0)
    for x, w in ((2.2, "hair"), (6.7, "feather"), (11.2, "silk")):
        c.text((x, 0.3), STRUT + w, color="mutedtext")
