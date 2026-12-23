"""Shared by the figures of A1, Chapter 9: a cut through a crystal of ions, a glass with a white cloud or a settled solid, a balance, a crucible and a
heap of white powder.

Chloride is blue and large, silver is orange and small, and a guest is violet with a ring. A white solid has a grey edge, so that it can be seen on
white paper.
"""

import math

import numpy as np
from _a1 import ANALYTE, GREY, INDICATOR, MATRIX, PRODUCT, RIGHT, STRUT, TITRANT, WRONG, cross, hook, page, tint
from _a1_02 import WALL, WATER, W, box, go, ion, lines, round_way
from _a1_numbers import KSP

SOLID, RIM = "#FFFFFF", "#64748B"
CL, AG, GUEST = ANALYTE, TITRANT, INDICATOR


def ball(c, x, y, kind, a):
    """One ion of a crystal with the spacing a. kind is Cl, Ag, I (iodide), or guest."""
    if kind == "Cl":
        c.circle((x, y), 0.5 * a, n=16, fill=tint(CL, 0.45), color=CL, width=0.5)
    elif kind == "Ag":
        c.circle((x, y), 0.36 * a, n=14, fill=tint(AG, 0.2), color=AG, width=0.5)
    elif kind == "I":
        c.circle((x, y), 0.56 * a, n=18, fill=tint(GUEST, 0.45), color=GUEST, width=0.6)
    elif kind == "guest":
        c.circle((x, y), 0.52 * a, n=18, fill=tint(GUEST, 0.1), color=GUEST, width=0.5)
        c.circle((x, y), 0.2 * a, n=10, fill="white", color=None)
    else:
        raise ValueError(kind)


def salt(c, x, y, nx, ny, a=0.24, holes=(), guests=(), start=0, anion="Cl"):
    """A cut through a crystal: nx by ny ions that take turns, with the lower left ion at (x, y). holes are places filled with water, guests are
    places with a foreign ion. Gives the numbers of chloride and silver ions."""
    m, count = 0.62 * a, {anion: 0, "Ag": 0}
    c.polygon([(x - m, y - m), (x + (nx - 1) * a + m, y - m), (x + (nx - 1) * a + m, y + (ny - 1) * a + m), (x - m, y + (ny - 1) * a + m)], fill="#F8FAFC", color=RIM, width=0.9)
    for i, j in holes:
        c.polygon([(x + (i + s) * a, y + (j + t) * a) for s, t in ((-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5))], fill="#BFDBFE", color="#BFDBFE", width=0.5)
    for i in range(nx):
        for j in range(ny):
            if (i, j) in holes:
                continue
            kind = anion if (i + j + start) % 2 == 0 else "Ag"
            if (i, j) in guests:
                ball(c, x + i * a, y + j * a, "guest", a)
                continue
            count[kind] += 1
            ball(c, x + i * a, y + j * a, kind, a)
    return count


def glass(c, x, y, w=2.6, h=2.6, level=0.75, colour=WATER):
    """An open glass with straight walls; the middle of its floor is at (x, y). Gives the height of the liquid."""
    b, top = w / 2, y + level * h
    if level:
        c.polygon([(x - b, y), (x + b, y), (x + b, top), (x - b, top)], fill=colour, color=None)
        c.segment((x - b, top), (x + b, top), color=ANALYTE, width=0.7)
    c.path([(x - b, y + h), (x - b, y), (x + b, y), (x + b, y + h)], color=WALL, width=1.5)
    return top


def snow(c, x0, y0, x1, y1, n, r, seed, fill=SOLID, edge=RIM, width=0.4):
    """n white grains of about the radius r in a box, no two of them on one another."""
    rng, out = np.random.default_rng(seed), []
    for _ in range(400 * n):
        x, y, q = rng.uniform(x0 + r, x1 - r), rng.uniform(y0 + r, y1 - r), r * rng.uniform(0.75, 1.0)
        if all(math.hypot(x - a, y - b) > 1.15 * (q + s) for a, b, s in out):
            out.append((x, y, q))
            t = rng.uniform(0, math.pi)
            c.polygon([(x + q * math.cos(t + k * math.pi / 2), y + q * math.sin(t + k * math.pi / 2)) for k in range(4)], fill=fill, color=edge, width=width)
        if len(out) == n:
            return out
    raise ValueError(f"only {len(out)} of {n} grains fit")


def floor_layer(c, x, y, w, h, seed=1, fill=SOLID):
    """A settled solid with an uneven top, on the floor of a glass of the width w."""
    rng = np.random.default_rng(seed)
    n = 9
    top = [(x - w / 2 + w * i / n, y + h * k) for i, k in enumerate(rng.uniform(0.82, 1.08, n + 1))]
    c.polygon([(x - w / 2, y), *top, (x + w / 2, y)], fill=fill, color=RIM, width=0.8)


def heap(c, x, y, w, h, fill=SOLID):
    """A heap of powder on something flat; the middle of its foot is at (x, y)."""
    c.polygon([(x + w * (k / 20 - 0.5), y + h * math.sin(math.pi * k / 20) ** 0.8) for k in range(21)], fill=fill, color=RIM, width=1.0)


def watch_glass(c, x, y, w=2.0):
    """A shallow dish of glass. The heap can stand at (x, y)."""
    c.path([(x + w * (k / 16 - 0.5), y - 0.12 + 0.3 * (2 * k / 16 - 1) ** 2) for k in range(17)], color=WALL, width=1.6)


def balance(c, x, y, words, w=3.4):
    """A balance on a table with its number. Gives the height of the pan."""
    c.rounded_rect(x - w / 2, y, x + w / 2, y + 0.95, 0.12, fill="#E5E7EB", color=WALL, width=1.2)
    c.rounded_rect(x - w * 0.36, y + 0.17, x + w * 0.36, y + 0.78, 0.06, fill="#F0FDF4", color=WALL, width=0.7)
    c.text((x, y + 0.475), STRUT + words)
    c.segment((x, y + 0.95), (x, y + 1.2), color=WALL, width=3.0)
    c.segment((x - 0.36 * w, y + 1.23), (x + 0.36 * w, y + 1.23), color=WALL, width=2.4)
    return y + 1.27


def crucible(c, x, y, w=1.3, h=1.0, solid=0.0):
    """A small crucible of porcelain; the middle of its foot is at (x, y)."""
    a, b = 0.3 * w, 0.5 * w
    c.polygon([(x - a, y), (x + a, y), (x + b, y + h), (x - b, y + h)], fill="#F1F5F9", color=WALL, width=1.3)
    if solid:
        s = a + (b - a) * solid
        c.polygon([(x - a * 0.86, y + 0.08), (x + a * 0.86, y + 0.08), (x + s * 0.88, y + solid * h), (x - s * 0.88, y + solid * h)], fill=SOLID, color=RIM, width=0.8)


KS = {"I": KSP["AgI"], "Br": 5.4e-13, "Cl": KSP["AgCl"]}


def silver_curve(v, v0, c_ag, halides):
    """pAg after v mL of silver nitrate (c_ag mol/L) in v0 mL with halides {name: mol/L}, as if each solid were pure."""
    t = v0 + v
    have, silver = {k: x * v0 / t for k, x in halides.items()}, c_ag * v / t
    low, high = -1.0, 20.0                # the balance of silver falls when pAg grows
    for _ in range(80):
        p = (low + high) / 2
        ag = 10 ** -p
        if ag + sum(max(0.0, x - KS[k] / ag) for k, x in have.items()) > silver:
            low = p
        else:
            high = p
    return p


def head(c, xs, y, words):
    """The titles over the parts of a figure."""
    for x, t in zip(xs, words, strict=True):
        c.text((x, y), STRUT + f"\\textbf{{{t}}}")


__all__ = ["AG", "ANALYTE", "CL", "GREY", "GUEST", "INDICATOR", "MATRIX", "PRODUCT", "RIGHT", "RIM", "SOLID", "STRUT", "TITRANT", "W", "WALL", "WATER", "WRONG", "balance",
           "ball", "box", "cross", "crucible", "floor_layer", "glass", "go", "head", "heap", "hook", "ion", "lines", "page", "round_way", "salt", "silver_curve", "snow", "tint",
           "watch_glass"]
