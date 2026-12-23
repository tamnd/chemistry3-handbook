"""A1, Chapter 9, fig:grv-grains. Three solids with 48 pairs of ions each: small grains, two large ones, four with holes."""

import math

import numpy as np
from _a1_09 import AG, ANALYTE, CL, STRUT, W, ball, box, page

from chb.figlib import FULL, figure

H = 2.95
A = 0.27


def grain(c, x, y, nx, ny, holes=(), turn=0.0):
    """nx by ny ions around (x, y), turned by an angle; holes are places with water. Gives the numbers of the ions."""
    m, u, v, n = 0.64 * A, math.cos(turn), math.sin(turn), {"Cl": 0, "Ag": 0}

    def at(p, q):
        p, q = p - (nx - 1) * A / 2, q - (ny - 1) * A / 2
        return x + p * u - q * v, y + p * v + q * u
    c.polygon([at(-m, -m), at((nx - 1) * A + m, -m), at((nx - 1) * A + m, (ny - 1) * A + m), at(-m, (ny - 1) * A + m)], fill="#F8FAFC", color="#64748B", width=0.9)
    for i, j in holes:
        c.polygon([at((i + s) * A, (j + t) * A) for s, t in ((-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5))], fill="#93C5FD", color="#93C5FD", width=0.5)
    for i in range(nx):
        for j in range(ny):
            if (i, j) not in holes:
                kind = "Cl" if (i + j) % 2 == 0 else "Ag"
                n[kind] += 1
                ball(c, *at(i * A, j * A), kind, A)
    return n


@figure("a1-09-problem-grains-to-recipe", size=(FULL, H), aspect="auto", kind="particles",
        alt="Three fields with crystals, drawn on the same scale. P: twelve small grains with 4 pairs of ions each. Q: two large grains with 24 pairs each. R: four grains with 12 pairs each, and in the middle of each one is a blue hole with water.")
def three(c):
    page(c, FULL, H)
    s, top, low = W / 3, 6.55, 1.2
    total = []
    for i, name in enumerate("PQR"):
        box(c, i * s + 0.12, low, (i + 1) * s - 0.12, top, fill="#EFF6FF")
        c.text(((i + 0.5) * s, 7.0), STRUT + f"\\textbf{{{name}}}")
        n, rng, x0 = {"Cl": 0, "Ag": 0}, np.random.default_rng(3), i * s
        if name == "P":
            jobs = [(x0 + 0.95 + 1.3 * p + rng.uniform(-0.03, 0.03), 1.95 + 1.28 * q + rng.uniform(-0.1, 0.1), 4, 2, (), rng.uniform(-0.28, 0.28)) for q in range(4) for p in range(3)]
        elif name == "Q":
            jobs = [(x0 + 1.75, 2.65, 8, 6, (), 0.12), (x0 + 2.65, 5.1, 8, 6, (), -0.1)]
        else:
            hole = tuple((p, q) for p in (2, 3) for q in (1, 2, 3))
            jobs = [(x0 + 1.17, 2.4, 6, 5, hole, 0.12), (x0 + 3.3, 2.75, 6, 5, hole, -0.2), (x0 + 1.18, 4.75, 6, 5, hole, -0.15), (x0 + 3.3, 5.15, 6, 5, hole, 0.18)]
        for job in jobs:
            got = grain(c, *job)
            assert got["Cl"] == got["Ag"]
            for k in n:
                n[k] += got[k]
        total.append((len(jobs), n["Cl"], n["Ag"]))
    assert total == [(12, 48, 48), (2, 48, 48), (4, 48, 48)]
    for x, kind, t, colour in ((2.2, "Ag", "silver", AG), (5.4, "Cl", "chloride", CL)):
        ball(c, x, 0.5, kind, 0.42)
        c.text((x + 0.35, 0.5), STRUT + t, pos="right", color=colour)
    c.polygon([(9.1, 0.35), (9.4, 0.35), (9.4, 0.65), (9.1, 0.65)], fill="#93C5FD", color=None)
    c.text((9.6, 0.5), STRUT + "water", pos="right", color=ANALYTE)
