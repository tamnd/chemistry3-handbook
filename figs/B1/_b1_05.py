"""Shared by the figures of B1, Chapter 5: one small chain of 19 beads, folded and open, a tube through measured atoms, and the melting of a protein.

    p = ball(c, 3.0, 3.0, 0.55)              # the chain folded: 7 beads inside, 12 outside. Gives the places of the beads
    p = beads(c, places, SMALL)              # the same chain at other places
    p = along(points, 19, 0.5)               # places at equal steps along a drawn line, for an open chain
    tube(c, ca, x, y, turn, tilt, scale)     # the path of a measured chain, nearer parts darker and thicker
    share(335)                               # the open part of ribonuclease at 335 K

The small chain is no real protein. Beads 5 and 13 are cysteines with a bridge.
"""

import csv
import math
from pathlib import Path

import numpy as np
from _b1 import OILY, PROTEIN, badge, tint
from _b1_04 import spline, turned
from _b1_numbers import R

DATA = Path(__file__).resolve().parents[2] / "data/B1"
SULFUR, PALE = "#A16207", "#FDE68A"                        # the bridges and the ground of a cysteine
HOT, COLD = "#C2410C", "#1D4ED8"
BRIDGES = ((26, 84), (40, 95), (58, 110), (65, 72))
HEAT, MIDDLE = 476.0, 335.0                                # ribonuclease at pH 6, Klink 2000: kJ/mol and K

# A path through the 19 places of a hexagon (coordinates on a net of triangles), and what each bead is
PATH = ((-2, 1), (-2, 2), (-1, 1), (-1, 2), (0, 2), (0, 1), (1, 1), (2, 0), (1, 0), (2, -1), (2, -2), (1, -2), (1, -1), (0, 0), (0, -1), (0, -2),
        (-1, -1), (-1, 0), (-2, 0))
SMALL = ("plus", "polar", "oily", "minus", "polar", "cys", "plus", "minus", "oily", "polar", "polar", "plus", "oily", "cys", "oily", "minus", "polar", "oily",
         "minus")


def _inside(s):
    return max(abs(s[0]), abs(s[1]), abs(s[0] + s[1])) <= 1


assert len(set(PATH)) == 19 and all(abs(a - c) <= 1 and abs(b - d) <= 1 and abs(a + b - c - d) <= 1 for (a, b), (c, d) in zip(PATH, PATH[1:]))
assert all(_inside(s) == (k in ("oily", "cys")) for s, k in zip(PATH, SMALL))


def places(x, y, step=0.55, turn=0.0):
    """The places of the 19 beads of the folded chain with its middle at (x, y)."""
    t = math.radians(turn)
    out = []
    for q, r in PATH:
        u, v = step * (q + r / 2), step * r * math.sqrt(3) / 2
        out.append((x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t)))
    return np.array(out)


def along(points, n, step, start=0.0):
    """n places at equal distances along a smooth line through the points. An error when the line is too short."""
    p = spline(points, 40)
    far = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
    want = start + step * np.arange(n)
    if want[-1] > far[-1] + 1e-6:
        raise ValueError(f"the line is {far[-1]:.2f} long, and {want[-1]:.2f} is needed")
    return np.stack([np.interp(want, far, p[:, 0]), np.interp(want, far, p[:, 1])], axis=1)


def opened(x, y, u=0.62, tails=((112, 150, 168, 112, 96), (112, 150, 168, 112, 96)), turn=0.0):
    """The places of the 19 beads when the chain is open and its bridge is whole: a loop of beads 5 to 13 with its middle at (x, y), and two tails. tails are
    the directions of the steps of the left tail (the right one is its mirror image), in degrees from the right, before the loop is turned."""
    rad = u / (2 * math.sin(math.radians(20)))
    p = np.zeros((19, 2))
    for k in range(9):
        a = math.radians(110 + 40 * k)
        p[5 + k] = rad * math.cos(a), rad * math.sin(a)
    for side, start, step, way in ((1, 5, -1, tails[0]), (-1, 13, 1, tails[1])):
        q = p[start]
        for n, a in enumerate(way, 1):
            q = q + u * np.array([side * math.cos(math.radians(a)), math.sin(math.radians(a))])
            p[start + step * n] = q
    t = math.radians(turn)
    return p @ np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]]) + (x, y)


def bead(c, kind, x, y, r):
    """One bead. A cysteine is yellow with an S."""
    if kind != "cys":
        badge(c, kind, x, y, r)
        return
    c.circle((x, y), r, fill=PALE, color=SULFUR, width=1.0)
    if r >= 0.15:
        c.label((x, y), r"\mathrm{S}", pos="center", color=SULFUR, size="footnotesize" if r >= 0.2 else "scriptsize")


def bridge(c, p, q, r=0.0, width=2.4):
    """An S-S bridge between two places, from edge to edge."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    c.segment(p + r * u, q - r * u, color=SULFUR, width=width)


def beads(c, at, kinds=SMALL, r=0.2, line=PROTEIN, width=2.0, bridges=((5, 13),)):
    """A chain of beads on a thick line."""
    c.path(at, color=line, width=width)
    for i, j in bridges:
        bridge(c, at[i], at[j], r)
    for (x, y), kind in zip(at, kinds):
        bead(c, kind, x, y, r)
    return at


def ball(c, x, y, step=0.55, turn=0.0, r=None, cloud=True, line=PROTEIN, kinds=SMALL, bridges=((5, 13),)):
    """The folded chain on the ground of its outline."""
    at = places(x, y, step, turn)
    if cloud:
        t = np.linspace(0, 2 * math.pi, 7)[:6] + math.radians(turn)
        edge = np.array([(x + 2 * step * math.cos(a), y + 2 * step * math.sin(a)) for a in t])
        c.path(np.vstack([edge, edge[:1]]), color=tint(PROTEIN, 0.85), width=1.55 * step / (2.54 / 72.27), closed=True, fill=tint(PROTEIN, 0.85))
    return beads(c, at, kinds, r or 0.36 * step, line, bridges=bridges)


def thread(c, points, colour=PROTEIN, width=2.0, halo=1.6, n=10):
    """A smooth line with a white edge, so that a crossing reads as one line above the other."""
    p = spline(points, n) if n > 1 else np.asarray(points, float)
    c.path(p, color="white", width=width + 2 * halo)
    c.path(p, color=colour, width=width)
    return p


def rows(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ribonuclease():
    """{(residue, atom): place in Å} of 7RSA, with the middle of the α carbons at zero."""
    at = {(int(r["residue"]), r["atom"]): np.array([float(r[k]) for k in ("x_A", "y_A", "z_A")]) for r in rows("ribonuclease-bridges/extract/atoms.csv")}
    m = np.mean([p for (_, a), p in at.items() if a == "CA"], axis=0)
    return {k: p - m for k, p in at.items()}


def ubiquitin():
    """The α carbons of 1UBQ, the side chains near the middle, the distance of each side chain to the middle and the spread B of each residue."""
    side, ca = {}, []
    for r in rows("ubiquitin-backbone/extract/backbone.csv"):
        if r["atom"] == "CA":
            ca.append([float(r[k]) for k in ("x_A", "y_A", "z_A")])
    m = np.mean(ca, axis=0)
    for r in rows("ubiquitin-backbone/extract/side-chains.csv"):
        side.setdefault((int(r["residue"]), r["name"]), {})[r["atom"]] = np.array([float(r[k]) for k in ("x_A", "y_A", "z_A")]) - m
    more = rows("ubiquitin-backbone/extract/residues.csv")
    return np.array(ca) - m, side, [float(r["to_middle_A"]) for r in more], [float(r["mean_B_A2"]) for r in more]


def _mix(a, b, t):
    p, q = ([int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in (a, b))
    return "#" + "".join(f"{round(u + t * (v - u)):02X}" for u, v in zip(p, q))


def tube(c, ca, x, y, turn=0.0, tilt=0.0, scale=0.1, colour=PROTEIN, width=3.0, n=6, extra=(), each=None):
    """The path through the α carbons ca (Å), from back to front: what is near is darker and thicker. each gives a colour for every residue. extra are pairs
    (depth in Å, a function without arguments), drawn in the same order from back to front. Gives the map from a place in Å to (x, y, depth)."""
    ca = np.asarray(ca, float)
    p = turned(spline(ca, n), turn, tilt)
    low, high = p[:, 2].min(), p[:, 2].max()

    def on(q):
        a, b, z = turned(np.asarray(q, float), turn, tilt)
        return x + scale * a, y + scale * b, z
    flat = np.stack([x + scale * p[:, 0], y + scale * p[:, 1]], axis=1)
    parts = []
    for k in range(len(p) - 1):
        z = (p[k, 2] + p[k + 1, 2]) / 2
        t = (z - low) / (high - low)
        shade = _mix("#FFFFFF", each[min(int(k / n + 0.5), len(ca) - 1)] if each else colour, 0.72 + 0.28 * t if each else 0.4 + 0.6 * t)
        w = width * (0.75 + 0.5 * t)

        def piece(k=k, shade=shade, w=w):
            a, b = max(k - 1, 0), min(k + 2, len(p) - 1)
            c.path(flat[k:k + 2], color="white", width=w + 1.6)
            c.path(flat[a:b + 1], color=shade, width=w)
        parts.append((z, piece))
    for _, do in sorted([*parts, *extra], key=lambda q: q[0]):
        do()
    return on


def coil(seed, n=124, pairs=()):
    """A loose chain of n residues in space (Å), made by a small simulation with springs: neighbours stand 3.8 Å apart, no two come nearer than 5 Å, and the
    pairs stand 5.5 Å apart. For drawings of open chains. The same seed gives the same chain."""
    rng = np.random.default_rng(seed)
    d = rng.normal(size=(n, 3))
    for k in range(1, n):
        d[k] = d[k] + 0.6 * d[k - 1]
        d[k] /= np.linalg.norm(d[k])
    p = 3.8 * np.cumsum(d, axis=0)
    i, j = np.triu_indices(n, 2)
    pi, pj = np.array([a - 1 for a, _ in pairs], int), np.array([b - 1 for _, b in pairs], int)
    for step in range(900):
        f = np.zeros_like(p)

        def pull(a, b, length, strength, only=False):
            v = p[b] - p[a]
            r = np.linalg.norm(v, axis=1) + 1e-9
            g = strength * (r - length) / r
            if only:
                g = np.where(r < length, g, 0)
            np.add.at(f, a, g[:, None] * v)
            np.add.at(f, b, -g[:, None] * v)
        pull(np.arange(n - 1), np.arange(1, n), 3.8, 0.35)
        pull(i, j, 5.0, 0.2, only=True)
        if len(pi):
            pull(pi, pj, 5.5, 0.05 + 0.2 * min(1, step / 500))
        p += np.clip(f, -1.5, 1.5) + (0.25 * (1 - step / 700) if step < 700 else 0) * rng.normal(size=p.shape)
    p -= p.mean(axis=0)
    _, _, axes = np.linalg.svd(p, full_matrices=False)
    if np.linalg.det(axes) < 0:
        axes[2] *= -1
    return p @ axes.T


def energy(t, heat=HEAT, middle=MIDDLE):
    """The balance of folding in kJ/mol at t kelvin, with the simple formula of the text."""
    return -heat * (1 - t / middle)


def open_share(dg, t=298.15):
    """The open part of the chains for a balance of folding dg in kJ/mol."""
    return 1 / (1 + math.exp(-dg / (R * t)))


def share(t, heat=HEAT, middle=MIDDLE):
    return open_share(energy(t, heat, middle), t)


assert abs(share(335) - 0.5) < 1e-9 and round(100 * share(330), 1) == 7.0 and round(100 * share(340), 1) == 92.5

__all__ = ["BRIDGES", "COLD", "DATA", "HEAT", "HOT", "MIDDLE", "OILY", "PALE", "PATH", "SMALL", "SULFUR", "along", "ball", "bead", "beads", "bridge", "coil", "energy", "open_share", "opened", "places", "ribonuclease", "rows",
           "share", "spline", "thread", "tube", "turned", "ubiquitin"]
