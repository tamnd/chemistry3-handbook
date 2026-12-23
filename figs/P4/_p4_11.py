"""Shared by the figures of P4, Chapter 11: the law of an enzyme and of a surface, a cup with foam, a pocket, a tray of places.

The old way is grey and the new way is green on every page of the chapter. A helper is green too. What is used up is blue and what
forms is orange, as in the whole volume. Each number that stands in the text too is compared with it by an `assert`.
"""

import csv
import os

from _p4_01 import WATER
from _p4_10 import (BACK, FILL, FORMED, FORWARD, FULL, GREY, HIDDEN, ROOT, UNDER, USED, WIDE, ball, card, dots, frame, lines, math, np, page,
                    pill, pl, ring, rings, tint, way)

OLD, NEW = GREY, FORWARD


def full(s, k=1.0):
    """The share of the enzyme or of the places that is full."""
    return s / (k + s)


def both(a, b):
    """The rate of two guests on one surface, eq:hel-two-on-one, with k = 1."""
    return a * b / (1 + a + b) ** 2


# ------------------------------------------------------------------------------- hills
def hills(levels, xs, n=40):
    """A smooth line through levels at the places xs: the start, a top, a valley, a top, ..., the end."""
    px, py = [xs[0]], [levels[0]]
    for i in range(len(levels) - 1):
        for u in np.linspace(0, 1, n + 1)[1:]:
            px.append(xs[i] + u * (xs[i + 1] - xs[i]))
            py.append(levels[i] + (levels[i + 1] - levels[i]) * (1 - math.cos(math.pi * u)) / 2)
    return np.array(px), np.array(py)


# ------------------------------------------------------------------------------- the lab
def cup(c, x, y, w=2.6, h=2.6, level=0.35, foam=0.0, label="", seed=1, label_y=0.55):
    """A wide open cup with its foot at (x, y). level and foam are parts of its height. Gives back the height of the liquid."""
    a, b = 0.42 * w, 0.5 * w
    wide = lambda t: a + (b - a) * t
    c.path([(x - wide(level), y + level * h), (x - a, y), (x + a, y), (x + wide(level), y + level * h)], closed=True, color=None,
           fill=tint(WATER, 0.82), layer=UNDER)
    c.segment((x - wide(level), y + level * h), (x + wide(level), y + level * h), color=WATER, width=0.7)
    if foam:
        rng = np.random.default_rng(seed)
        t = level
        while t < level + foam:
            r = 0.085 * h / 2.6 * (0.8 + 0.5 * rng.random())
            n = int(2 * wide(t) / (2 * r))
            for i in range(n):
                p = (x - wide(t) + (2 * i + 1) * wide(t) / n, y + t * h + r + 0.05 * rng.random())
                c.circle(p, r * (0.95 + 0.25 * rng.random()), n=18, width=0.4, color="muted", fill="white", layer=FILL)
            t += 1.7 * r / h
    c.path([(x - b, y + h), (x - a, y), (x + a, y), (x + b, y + h)], width=1.2)
    if label:
        c.rounded_rect(x - 0.32 * w, y + label_y * h - 0.27, x + 0.32 * w, y + label_y * h + 0.27, 0.06, color="muted", fill="white", width=0.6)
        c.text((x, y + label_y * h), label, pos="center", size="footnotesize", tick=True)
    return y + level * h


# ------------------------------------------------------------------------------- a pocket and a tray of places
def enzyme(c, x, y, r=0.5, guest="", color=NEW, letters=False, letter=""):
    """An enzyme as a round body with a pocket at its top. guest is "" (empty), "S" or "P"."""
    q = 0.52 * r                                       # the radius of the pocket
    a0 = 180 - math.degrees(math.acos(q / r)) - 14
    rim = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in np.linspace(90 + (a0 - 90), 450 - (a0 - 90), 60)]
    hole = [(x + q * math.cos(math.radians(a)), y + 0.86 * r + q * math.sin(math.radians(a))) for a in np.linspace(5, -185, 30)]
    c.path([*rim, *hole], closed=True, width=0.9, color=color, fill=tint(color, 0.72), layer=FILL)
    if guest:
        k = USED if guest == "S" else FORMED
        c.circle((x, y + 0.86 * r), 0.86 * q, n=40, width=0.8, color=k, fill=tint(k, 0.55))
        if letters:
            c.label((x, y + 0.86 * r), "\\mathrm{" + guest + "}", pos="center", size="footnotesize", tick=True)
    if letter:
        c.label((x, y - 0.25 * r), letter, pos="center")


def free(c, x, y, guest="S", r=0.225, letters=True):
    """A molecule of S or P that is not in a pocket."""
    k = USED if guest == "S" else FORMED
    c.circle((x, y), r, n=40, width=0.8, color=k, fill=tint(k, 0.55))
    if letters:
        c.label((x, y), "\\mathrm{" + guest + "}", pos="center", size="footnotesize", tick=True)


def tray(c, x, y, rows, step=0.42, letters=True):
    """Places of a surface seen from above; rows has one string for each row, with A, B or a dot for an empty place."""
    for j, row in enumerate(rows):
        for i, s in enumerate(row):
            p = (x + (i + 0.5) * step, y - (j + 0.5) * step)
            h = 0.46 * step
            c.polygon([(p[0] - h, p[1] - h), (p[0] + h, p[1] - h), (p[0] + h, p[1] + h), (p[0] - h, p[1] + h)], color="light", width=0.6,
                      fill=tint("ink", 0.95), layer=UNDER)
            if s != ".":
                k = USED if s == "A" else FORMED
                c.circle(p, 0.4 * step, n=30, width=0.7, color=k, fill=tint(k, 0.62), layer=FILL)
                if letters:
                    c.label(p, "\\mathrm{" + s + "}", pos="center", size="scriptsize", tick=True)


def neighbours(rows):
    """The pairs of an A beside a B, as ((i, j), (i, j))."""
    out = []
    for j, row in enumerate(rows):
        for i, s in enumerate(row):
            for di, dj in ((1, 0), (0, 1)):
                if i + di < len(row) and j + dj < len(rows) and {s, rows[j + dj][i + di]} == {"A", "B"}:
                    out.append(((i, j), (i + di, j + dj)))
    return out


# ------------------------------------------------------------------------------- glucose and the pH (hudson1907)
with open(os.path.join(ROOT, "data", "P4", "hudson-1907", "extract", "table-2.csv"), encoding="utf-8") as _f:
    _t = list(csv.DictReader(_f))
KW = 1.4e-14                                           # the value that Hudson used
K0, KH, KOH = 0.0221, 0.594, 2.25e4                    # 1/min and L/(mol min)
_h = np.array([float(r["concentration_mol_per_L"]) if r["helper"] == "H" else KW / float(r["concentration_mol_per_L"]) for r in _t])
PH = -np.log10(_h)
K_SEEN = 2.302585 * np.array([float(r["k_log10_per_min"]) for r in _t])


def ph_law(ph, k0=K0, kh=KH, koh=KOH, kw=KW):
    """eq:hel-ph-law in 1/min."""
    h = 10.0 ** -ph
    return k0 + kh * h + koh * kw / h


assert len(PH) == 13 and np.mean(np.abs(ph_law(PH) / K_SEEN - 1)) < 0.06
BOTTOM = -math.log10(math.sqrt(KOH * KW / KH))
assert round(BOTTOM, 1) == 4.6


__all__ = [
    "BACK",
    "BOTTOM",
    "FILL",
    "FORMED",
    "FORWARD",
    "FULL",
    "GREY",
    "HIDDEN",
    "K0",
    "KH",
    "KOH",
    "KW",
    "K_SEEN",
    "NEW",
    "OLD",
    "PH",
    "ROOT",
    "UNDER",
    "USED",
    "WATER",
    "WIDE",
    "ball",
    "both",
    "card",
    "cup",
    "dots",
    "enzyme",
    "frame",
    "free",
    "full",
    "hills",
    "lines",
    "math",
    "neighbours",
    "np",
    "page",
    "ph_law",
    "pill",
    "pl",
    "ring",
    "rings",
    "tint",
    "tray",
    "way",
]
