"""O2, Chapter 12, fig:amn-rings. Imidazole, adenine and the core of haem, with what the nitrogen atoms do."""

import math

import numpy as np
from _o2_12 import FLESH, OUT, PAIR, PROTON, mark, mole, page, panel, tint, words

from chb.figlib import FULL, figure

H = 2.4


def haem(c, x, y, s):
    """The core of haem: four rings of five round an iron atom, joined at the corners by one carbon atom each. The side groups are left out."""
    five = [np.array(p) for p in ((0, 1.02), (0.55, 1.42), (0.34, 2.02), (-0.34, 2.02), (-0.55, 1.42))]
    ring = []
    for k in range(4):
        a = math.radians(90 * k)
        t = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
        p = [np.array([x, y]) + s * (t @ q) for q in five]
        ring.append(p)
        for i, j in ((1, 2), (2, 3), (3, 4)):
            c.path([p[i], p[j]], color="ink", width=1.1)
        for j in (1, 4):
            u = (p[j] - p[0]) / np.linalg.norm(p[j] - p[0])
            c.path([p[0] + 0.17 * u, p[j]], color="ink", width=1.1)
        w = np.array([x, y]) - p[0]
        w /= np.linalg.norm(w)
        c.path([p[0] + 0.18 * w, np.array([x, y]) - 0.3 * w], color=PAIR, width=1.3)
        words(c, *p[0], r"$\mathrm{N}$", PAIR)
    for k in range(4):
        a, b = ring[k][1], ring[(k + 1) % 4][4]
        m = (a + b) / 2
        w = (m - (x, y)) / np.linalg.norm(m - (x, y))
        c.path([a, m + 0.28 * s * w, b], color="ink", width=1.1)
    c.circle((x, y), 0.3, color=FLESH, width=1.0, fill=tint(FLESH, 0.7))
    words(c, x, y, r"$\mathrm{Fe}$", FLESH)


@figure("o2-12-rings-with-nitrogen-in-life", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three panels. Imidazole with an arrow in and an arrow out for a proton at the nitrogen atom that has a pair in the plane. Adenine with its NH2 group and a ring nitrogen atom, each with a dashed line "
            "for a hydrogen bond. The core of haem, only as a frame of single lines: four rings of five round an iron atom, with four nitrogen atoms that point to it.")
def rings(c):
    page(c, FULL, H)
    for x0, x1 in ((0.1, 3.7), (3.95, 8.35), (8.6, 13.36)):
        panel(c, x0, 0.75, x1, 5.95, "muted", 0.97)
    d = mole(c, "imidazole", 1.9, 3.9, 0.75, color="ink")
    x, y = d.atom(5)
    c.path([(x - 0.95, y - 1.15), (x - 0.22, y - 0.3)], color=PROTON, width=1.2, arrow="->")
    c.path([(x + 0.12, y - 0.35), (x + 0.55, y - 1.15)], color=PROTON, width=1.2, arrow="->")
    words(c, x - 1.05, y - 1.42, r"$\mathrm{H^+}$", PROTON)
    words(c, x + 0.68, y - 1.42, r"$\mathrm{H^+}$", PROTON)
    words(c, 1.9, 0.38, "takes and gives", PROTON)
    d = mole(c, "adenine", 6.1, 3.2, 0.68, color="ink")
    for k in (1, 3):
        mark(c, d, k, OUT, 0.3)
    x, y = d.atom(1)
    c.path([(x - 0.35, y + 0.12), (x - 1.25, y + 0.42)], color=OUT, width=1.2, dash="dashed")
    x, y = d.atom(3)
    c.path([(x - 0.33, y), (x - 0.75, y)], color=OUT, width=1.2, dash="dashed")
    words(c, 6.15, 0.38, "holds on", OUT)
    haem(c, 10.98, 3.35, 1.05)
    words(c, 10.98, 0.38, "holds iron", FLESH)
