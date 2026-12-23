"""Shared by the figures of Q1, Chapter 12: tables of zeros and ones, their levels and functions, and the drawings of rings and chains.

Every number in a figure comes from `solve` here, and the figures compare it with the number that the text prints. Blue with a
plus and orange with a minus are the signs of a function. Violet is the square of a function or the number of electrons. A filled
level is a dark line with its electrons as arrows, and an empty level is a pale one. A larger x is drawn lower, because beta is negative.
"""

import math

import numpy as np
from _q1 import GREY, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, STRUT, TOTAL, page, tint

from chb.figlib import BACK, FILL, FULL, MAIN, MARK
from chb.figlib import physics as pl

GAIN = "#166534"
CARBON = "#4B5563"


# ------------------------------------------------------------------------------- the model
def chain(n):
    return [(i, i + 1) for i in range(n - 1)]


def ring(n):
    return chain(n) + [(0, n - 1)]


def matrix(n, bonds):
    a = np.zeros((n, n))
    for i, j in bonds:
        a[i, j] = a[j, i] = 1
    return a


def solve(n, bonds):
    """The numbers x from the largest (lowest level) down, and the functions as columns."""
    x, c = np.linalg.eigh(matrix(n, bonds))
    order = np.argsort(-x)
    return x[order], c[:, order]


def groups(x):
    """The places of equal levels, as lists."""
    out = []
    for i, v in enumerate(x):
        if out and abs(x[out[-1][0]] - v) < 1e-7:
            out[-1].append(i)
        else:
            out.append([i])
    return out


def fill(x, electrons):
    """Electrons in each level. Equal levels share what is left."""
    occ, left = np.zeros(len(x)), electrons
    for g in groups(x):
        put = min(left, 2 * len(g))
        occ[g] = put / len(g)
        left -= put
    return occ


def cloud(n, bonds, electrons):
    """x, functions, occupation, the sum of x, the electrons at each atom, the order of each bond."""
    x, c = solve(n, bonds)
    occ = fill(x, electrons)
    p = (c * occ) @ c.T
    return x, c, occ, float(occ @ x), np.diag(p), {b: float(p[b]) for b in bonds}


assert round(cloud(6, ring(6), 6)[3], 3) == 8 and round(cloud(4, ring(4), 4)[3], 3) == 4 and round(cloud(4, chain(4), 4)[3], 3) == 4.472

NAPH = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (0, 9), (4, 9)]      # C1..C4, C4a, C5..C8, C8a
AZUL = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (3, 9)]      # C1..C3, C3a, C8a, C8..C4
TMM = [(0, 1), (0, 2), (0, 3)]


# ------------------------------------------------------------------------------- the places of the atoms, bond length 1
def corners(n, r=1.0, at=(0, 0), start=-90.0):
    """The corners of a ring in a circle of radius r, the first one at the bottom."""
    return [(at[0] + r * math.cos(math.radians(start + 360 * k / n)), at[1] + r * math.sin(math.radians(start + 360 * k / n))) for k in range(n)]


def radius(n, bond=1.0):
    return bond / (2 * math.sin(math.pi / n))


H = math.sqrt(3) / 2
NAPH_XY = [(H, 1), (2 * H, 0.5), (2 * H, -0.5), (H, -1), (0, -0.5), (-H, -1), (-2 * H, -0.5), (-2 * H, 0.5), (-H, 1), (0, 0.5)]


def _azulene():
    r5, r7 = radius(5), radius(7)
    c5, c7 = r5 * math.cos(math.pi / 5), -r7 * math.cos(math.pi / 7)
    five = [(c5 + r5 * math.cos(math.radians(a)), r5 * math.sin(math.radians(a))) for a in (72, 0, -72, -144, 144)]
    seven = [(c7 + r7 * math.cos(k * 2 * math.pi / 7 + math.pi / 7), r7 * math.sin(k * 2 * math.pi / 7 + math.pi / 7)) for k in range(1, 6)]
    return five + seven


AZUL_XY = _azulene()
assert all(abs(math.dist(AZUL_XY[a], AZUL_XY[b]) - 1) < 1e-9 for a, b in AZUL)
assert all(abs(math.dist(NAPH_XY[a], NAPH_XY[b]) - 1) < 1e-9 for a, b in NAPH)
TMM_XY = [(0, 0), (0, 1), (-H, -0.5), (H, -0.5)]


def zigzag(n, bond=1.0):
    """A chain along the page, its middle at the origin."""
    return [((i - (n - 1) / 2) * H * bond, (0.25 if i % 2 else -0.25) * bond) for i in range(n)]


def put(pts, at=(0, 0), s=1.0):
    return [(at[0] + s * p[0], at[1] + s * p[1]) for p in pts]


# ------------------------------------------------------------------------------- drawings
def sticks(c, pts, bonds, doubles=(), color="ink", width=1.3, gap=0.09, inside=None, short=0.0, layer=MAIN):
    """The lines between atoms. A double bond gets a second line on the side of `inside` (a point, or None for the middle of all atoms)."""
    mid = np.mean(np.array(pts), axis=0) if inside is None else np.array(inside)
    for b in bonds:
        p, q = np.array(pts[b[0]]), np.array(pts[b[1]])
        u = (q - p) / np.linalg.norm(q - p)
        c.segment(p + short * u, q - short * u, color=color, width=width, layer=layer)
        if b in doubles or b[::-1] in doubles:
            v = np.array([-u[1], u[0]])
            v = v if (mid - p) @ v > 0 else -v
            c.segment(p + gap * v + (0.13 + short) * u, q + gap * v - (0.13 + short) * u, color=color, width=width, layer=layer)


def atoms(c, pts, r=0.09, color=CARBON):
    for p in pts:
        c.circle(p, r, color=None, fill=color, layer=MARK)


def lobes(c, pts, values, scale=0.62, signs=True, size="footnotesize"):
    """One disc for each atom: its area grows with the square of the coefficient, its colour and its sign are those of the coefficient."""
    for p, v in zip(pts, values, strict=True):
        if abs(v) < 1e-6:
            continue
        colour = PLUS if v > 0 else MINUS
        r = scale * abs(v)
        c.circle(p, r, color=colour, width=0.8, fill=tint(colour, 0.62), layer=FILL)
        if signs and r > 0.15:
            c.label(p, "+" if v > 0 else "{-}", pos="center", size=size, tick=True)


def squares(c, pts, values, scale=1.0, color=SQUARE, k=0.45):
    """One disc for each atom, its area grows with the value."""
    for p, v in zip(pts, values, strict=True):
        if v > 1e-4:
            c.circle(p, scale * math.sqrt(v), color=color, width=0.8, fill=tint(color, k), layer=FILL)


def electron(c, x, y, up=True, h=0.36, color=TOTAL):
    a, b = (y - h / 2, y + h / 2) if up else (y + h / 2, y - h / 2)
    c.path([(x, a), (x, b)], color=color, width=1.0, arrow="->", layer=MARK)


def levels(c, x0, y0, scale, xs, electrons=0, w=0.62, gap=0.16, h=0.4, names=None, arrows=True, side="right", singles=True):
    """The levels of one molecule. x0 is the middle, y0 the height of alpha, scale the centimetres for one beta. Equal levels stand side
    by side. Electrons fill from below, and two in equal levels take one each. names is a function from x to the label at the side."""
    left = electrons
    for g in groups(xs):
        n, v = len(g), xs[g[0]]
        y = y0 - scale * v
        here = min(left, 2 * n)
        left -= here
        full = [2 if here >= 2 * n else 0] * n
        if 0 < here < 2 * n:
            full = [1 + (here - n > i) if here >= n else int(i < here) for i in range(n)]
        total = n * w + (n - 1) * gap
        for i in range(n):
            a = x0 - total / 2 + i * (w + gap)
            on = full[i] > 0
            c.segment((a, y), (a + w, y), color=TOTAL if on else GREY, width=2.0 if on else 1.2, layer=MAIN)
            if arrows and full[i] == 2:
                electron(c, a + 0.36 * w, y, True, h)
                electron(c, a + 0.64 * w, y, False, h)
            elif arrows and full[i] == 1:
                electron(c, a + 0.5 * w, y, True, h)
        if names:
            t = names(v)
            if t:
                c.label((x0 + (total / 2 if side == "right" else -total / 2), y), t, pos=side, gap=3, size="footnotesize", tick=True, halo=True)


def alpha(c, x0, x1, y, name=True, right=False):
    """The dashed line at the energy alpha."""
    c.segment((x0, y), (x1, y), color="muted", width=0.7, dash="dashed", layer=BACK)
    if name:
        c.label((x1 if right else x0, y), r"\alpha", pos="right" if right else "left", gap=3)


def num(v, digits=3):
    """A number for a label, with a minus sign and without a zero that says nothing."""
    s = f"{abs(v):.{digits}f}"
    s = s.rstrip("0").rstrip(".") if "." in s else s
    return ("{-}" if v < -1e-9 and float(s) else "") + (s or "0")


def table(c, x, y, a, cell=0.5, names=True, ones=PLUS):
    """The table of zeros and ones with its upper left corner at (x, y). Ones stand in tinted cells."""
    n = len(a)
    for i in range(n):
        for j in range(n):
            px, py = x + j * cell, y - (i + 1) * cell
            if a[i, j]:
                c.polygon([(px, py), (px + cell, py), (px + cell, py + cell), (px, py + cell)], color=None, fill=tint(ones, 0.8), layer=BACK)
            c.label((px + cell / 2, py + cell / 2), "1" if a[i, j] else "0", pos="center", size="footnotesize", tick=True, color="ink" if a[i, j] else "muted")
        if names:
            c.label((x - 0.24, y - (i + 0.5) * cell), str(i + 1), pos="center", size="footnotesize", tick=True, color=KINETIC)
            c.label((x + (i + 0.5) * cell, y + 0.24), str(i + 1), pos="center", size="footnotesize", tick=True, color=KINETIC)
    for i in range(n + 1):
        c.segment((x, y - i * cell), (x + n * cell, y - i * cell), color="light", width=0.6, layer=BACK)
        c.segment((x + i * cell, y), (x + i * cell, y - n * cell), color="light", width=0.6, layer=BACK)
    c.polygon([(x, y), (x + n * cell, y), (x + n * cell, y - n * cell), (x, y - n * cell)], color="ink", width=0.9)


def numbers(c, pts, r=0.21, names=None, color=KINETIC):
    """Atoms as white discs with their numbers."""
    for i, p in enumerate(pts):
        c.circle(p, r, color="ink", width=0.9, fill="white", layer=MARK)
        c.label(p, names[i] if names else str(i + 1), pos="center", size="footnotesize", tick=True, color=color)


def lines(c, x, y, *words, step=0.42, pos="center", gap=0, **kw):
    """Some lines of words under each other."""
    for i, w in enumerate(words):
        c.text((x, y - i * step), STRUT + w, pos=pos, gap=gap, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", r=0.12, width=0.7):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, layer=BACK)


def bar(c, x0, y0, x1, y1, color, k=0.55, width=0.8, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=tint(color, k), width=width, dash=dash)


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


# ------------------------------------------------------------------------------- the cloud in space, from a point above the ring
def flat(p, at, s, tilt=0.42):
    """A point (x, y) of the plane of the ring, seen from the side and from above."""
    return (at[0] + s * p[0], at[1] + s * tilt * p[1])


def dumbbell(c, x, y, h=0.62, w=0.2, value=1.0, layer=FILL):
    """A 2p function that stands on the plane: one half above and one below, with opposite signs."""
    t = np.linspace(0, 2 * math.pi, 40)
    for up in (1, -1):
        colour = PLUS if up * value > 0 else MINUS
        body = [(x + w * math.sin(a) * math.sin(a / 2) ** 1.0, y + up * h * (1 - math.cos(a)) / 2) for a in t]
        c.polygon(body, color=colour, width=0.8, fill=tint(colour, 0.6), layer=layer)


__all__ = [
    "AZUL", "AZUL_XY", "BACK", "CARBON", "FILL", "FULL", "GAIN", "GREY", "H", "KINETIC", "MAIN", "MARK", "MINUS", "NAPH", "NAPH_XY", "PLUS", "POTENTIAL",
    "SQUARE", "STRUT", "TMM", "TMM_XY", "TOTAL", "alpha", "atoms", "bar", "card", "chain", "cloud", "corners", "dumbbell", "electron", "fill", "flat", "frame",
    "groups", "levels", "lines", "lobes", "math", "matrix", "np", "num", "numbers", "page", "pl", "put", "radius", "ring", "solve", "squares", "sticks",
    "table", "tint", "zigzag",
]  # fmt: skip
