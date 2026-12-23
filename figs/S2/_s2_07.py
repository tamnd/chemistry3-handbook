"""Shared by the figures of S2, Chapter 7: a clear box with a lid, drops that hang, drops that fall, a hill and a sea.

Water in the air is never drawn. The dashed arrow `away` says where it goes. A drop that hangs is flat at the lid and round under it. A drop
that falls is round, and never has a tip."""

import math

import numpy as np
from _s2 import WATER, WATER_EDGE, Art, away, box, oval
from _s2_steam import whitecloud

CLEAR, CLEAR_LINE = "#FCEBAE", "#8A6A1E"
LID = {"cool": ("#CFE3F5", "#2F6DB5"), "warm": ("#F8D3BC", "#C2562E"), "clear": ("#EEF3F6", "#5B6472")}
COOL, WARM = "#2F6DB5", "#D9662B"
H = 2.0                                                      # the height of the box, in its own units
SIDE = [(-1.8, H), (-1.62, 0.0), (1.62, 0.0), (1.8, H)]
BIG_CLOUD = [(-2.2, 0.0, 0.62), (-1.5, 0.45, 0.8), (-0.6, 0.75, 0.95), (0.5, 0.85, 1.0), (1.45, 0.45, 0.82), (2.2, 0.0, 0.62), (-0.9, -0.05, 0.7), (0.2, -0.05, 0.75), (1.2, -0.05, 0.7)]

# drops under the lid, as (place, radius) in units of the box
SMALL = [(-1.45, 0.08), (-1.2, 0.07), (-0.93, 0.09), (-0.68, 0.07), (-0.42, 0.08), (-0.15, 0.09), (0.12, 0.07), (0.38, 0.08), (0.65, 0.09), (0.92, 0.07), (1.18, 0.08), (1.43, 0.08)]
JOINED = [(-1.3, 0.17), (-0.72, 0.09), (-0.3, 0.2), (0.28, 0.13), (0.8, 0.22), (1.38, 0.12)]
FEW = [(-1.2, 0.08), (-0.1, 0.07), (1.05, 0.08)]


def below(poly, y):
    """The part of a polygon under the height y: water is flat at the top."""
    q, out = np.asarray(poly, float), []
    for a, b in zip(q, np.roll(q, -1, axis=0), strict=True):
        if a[1] <= y:
            out.append(a)
        if (a[1] < y) != (b[1] < y):
            out.append(a + (b - a) * (y - a[1]) / (b[1] - a[1]))
    return np.array(out)


def hang(a, x, y, r):
    """A drop that hangs under a flat thing at the height y."""
    t = np.linspace(math.pi, 2 * math.pi, 18)
    a.shape([(x + r * math.cos(q), y + 1.15 * r * math.sin(q)) for q in t], WATER, WATER_EDGE, 1.1)
    a.shape(oval((x - 0.32 * r, y - 0.42 * r), 0.17 * r, 0.24 * r, n=12), "#FFFFFF", None)


def fall(a, x, y, r, bun=0.0):
    """A drop that falls: round, or with `bun` flat at the foot like a large drop of rain."""
    t = np.linspace(0, 2 * math.pi, 40)
    a.shape([(x + r * (1 + 0.18 * bun) * math.cos(q), y + r * math.sin(q) * (1 - 0.45 * bun if math.sin(q) < 0 else 1 - 0.05 * bun)) for q in t], WATER, WATER_EDGE, 1.2)
    a.shape(oval((x - 0.35 * r, y + 0.35 * r), 0.16 * r, 0.22 * r, turn=-35, n=14), "#FFFFFF", None)


def rainbox(a, lid="cool", drops=(), falling=(), level=0.55, arrows=(), ring=None):
    """The clear box on the line y = 0, 3.6 units wide and 2 high, cut open. `lid` names the colour of the lid or is None; `drops` hang under it; `falling` are
    (x, y, r); `arrows` are the places of the dashed arrows; `ring` is the place where a drop fell into the water."""
    p = np.array(SIDE)
    a.shape(p, CLEAR, None)
    if level:
        w = below(p, level)
        a.shape(w, WATER, None)
        e = w[w[:, 1] > level - 1e-6][:, 0]
        a.stroke([(e.min(), level), (e.max(), level)], WATER_EDGE, 1.8, soft=False)
    if ring is not None:
        for k in (0.16, 0.34):
            a.c.path(a.T(oval((ring, level - 0.02), k, 0.3 * k, n=24)), closed=True, color="#FFFFFF", width=1.4)
    a.stroke(p, CLEAR_LINE, 2.0, soft=False)
    for x in arrows:
        away(a, (x, level + 0.12), h=H - level - 0.45, sway=0.07)
    if lid:
        fill, line = LID[lid]
        a.shape(box(-1.95, H, 1.95, H + 0.2, 0.06), fill, line, 1.6)
    for x, r in drops:
        hang(a, x, H, r)
    for x, y, r in falling:
        fall(a, x, y, r)


def big_cloud(a, dark=False):
    """A wide soft cloud, about 5.6 units wide, round (0, 0.3)."""
    if dark:
        whitecloud(a, BIG_CLOUD, line="#6F7B88", fill="#D5DBE1", shade="#A9B2BC")
    else:
        whitecloud(a, BIG_CLOUD)


def rain(a, x0, x1, y0, y1, r=0.13, seed=1):
    """Large round drops that fall between the heights y0 and y1."""
    rows = max(2, round((y1 - y0) / (5.2 * r)))
    for i in range(rows):
        y = y1 - (i + 0.5) * (y1 - y0) / rows
        n = max(2, round((x1 - x0) / (5.5 * r)))
        for j in range(n):
            x = x0 + (j + 0.25 + 0.5 * ((i + seed) % 2)) * (x1 - x0) / n
            fall(a, x, y, r, bun=0.6)


def down(c, p, q, color="#2F6DB5", width=4.6):
    """A straight arrow from p to q, in centimetres."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    v = (q - p) / np.linalg.norm(q - p)
    n = np.array([-v[1], v[0]])
    a = Art(c)
    a.stroke([p, q - 0.3 * v], color, width, soft=False)
    a.shape([q, q - 0.42 * v + 0.27 * n, q - 0.42 * v - 0.27 * n], color, color, 0.8)


JUG = np.array([(-0.65, 0.0), (0.65, 0.0), (0.72, 1.9), (1.0, 2.3), (-0.7, 2.3)])


def lean(a, part=0.42):
    """A clear jug in a place with a turn, with water whose top is flat. Its lip is at (-0.7, 2.3) and at (1.0, 2.3)."""
    a.stroke([(0.62, 1.9), (1.25, 1.75), (1.2, 0.8), (0.62, 0.55)], CLEAR_LINE, 3.4)
    b = JUG * (-1, 1)
    a.shape(b, CLEAR, CLEAR_LINE, 1.6)
    q = a.T(b)
    y = q[:, 1].min() + part * (q[:, 1].max() - q[:, 1].min())
    Art(a.c).shape(below(q, y), WATER, None)
    a.shape(b, "none", CLEAR_LINE, 1.6)


def umbrella(a, color="#E4483C", line="#8E241C"):
    """An open umbrella, 3 units wide, with its hand at (0, 0) and its top at y = 2.5."""
    a.stroke([(0, -0.25), (0, 2.4)], "#5B6472", 2.6, soft=False)
    t = np.linspace(math.pi, 0, 30)
    top = [(1.5 * math.cos(q), 1.35 + 1.1 * math.sin(q)) for q in t]
    foot = [(1.5 - 1.0 * k - 1.0 * u, 1.35 + 0.18 * math.sin(math.pi * u)) for k in range(3) for u in np.linspace(0, 1, 10)]
    a.shape([*top, *foot], color, line, 1.3)
    for x in (-0.5, 0.5):
        a.stroke([(0, 2.45), (0.75 * x, 2.05), (x, 1.35)], line, 1.1)


def flake(a, p, r, color="#6FA6D6"):
    """A small crystal of snow with six arms."""
    q = np.asarray(p, float)
    for k in range(6):
        d = np.array([math.cos(math.radians(60 * k + 30)), math.sin(math.radians(60 * k + 30))])
        a.stroke([q, q + r * d], color, 1.6, soft=False)


def sheet(a, w=2.0, h=1.5):
    """A sheet of paper, 2 w units wide and 2 h high, round (0, 0)."""
    a.shape(box(-w, -h, w, h, 0.05), "#FFFFFF", "#B9AE98", 1.2)


__all__ = [
    "BIG_CLOUD",
    "CLEAR",
    "CLEAR_LINE",
    "COOL",
    "FEW",
    "JOINED",
    "LID",
    "SIDE",
    "SMALL",
    "WARM",
    "H",
    "big_cloud",
    "down",
    "fall",
    "flake",
    "hang",
    "lean",
    "rain",
    "rainbox",
    "sheet",
    "umbrella",
]
