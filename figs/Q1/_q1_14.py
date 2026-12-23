"""Shared by the figures of Q1, Chapter 14: bars and curves of the calculations in data/Q1/bonds-hf, little electrons, and tables.

One determinant is orange with a broken line or a hatched bar, a better calculation is blue with a full line, and a measurement is black.
The numbers of the text are checked here with an `assert`.
"""

import csv
import math
import os

import numpy as np
from _q1 import GREY, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, STRUT, TOTAL, page, tint

from chb.figlib import BACK, FILL, FULL, WIDE
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
DATA = os.path.join(ROOT, "data", "Q1", "bonds-hf", "extract")
SMALL, INK, WALL = "footnotesize", "#1F2328", "#64748B"
MOST = 4.8                                                        # inches, for a block of 0.9 of the text
HARTREE = 27.211386                                               # eV
ONE, BETTER, TRUE = MINUS, PLUS, TOTAL                            # one determinant, a better calculation, the measurement


def read(name):
    """A table of the data folder: a list of rows, numbers as numbers."""
    def value(t):
        try:
            return float(t)
        except ValueError:
            return t
    with open(os.path.join(DATA, name + ".csv"), newline="", encoding="utf-8") as f:
        return [{k: value(v) for k, v in r.items()} for r in csv.DictReader(f)]


# ------------------------------------------------------------------------------------------------ words and lines
def text(c, x, y, words, color=INK, pos="center", **kw):
    """Words at a point; "$...$" inside them is math."""
    kw.setdefault("size", SMALL)
    c.text((x, y), words + STRUT if words else words, pos=pos, color=color, **kw)


def turned(c, x, y, words, angle=90, anchor="south"):
    """Turned words. A raw piece knows no scale, so its place is reckoned here as the canvas does it: the page inside its edge."""
    (x0, x1, y0, y1), p = c.window, 2.54 * c.pad
    k = min((x1 - x0 - 2 * p) / (x1 - x0), (y1 - y0 - 2 * p) / (y1 - y0))
    px, py = (x1 - x0) * (1 - k) / 2 + k * x, (y1 - y0) * (1 - k) / 2 + k * y
    c.raw(rf"\node[rotate={angle},font=\{SMALL},anchor={anchor},inner sep=3pt] at ({px:.3f},{py:.3f}) {{{words}}};")


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def area(c, f, pts, color, k=0.85):
    """A filled piece of a graph, without an edge."""
    c.path([f(*p) for p in pts], closed=True, color=None, fill=tint(color, k), layer=FILL)


def cross(c, x0, y0, x1, y1):
    """A wrong picture is crossed out, as in the other volumes."""
    c.segment((x0, y0), (x1, y1), color=KINETIC, width=2.2)
    c.segment((x0, y1), (x1, y0), color=KINETIC, width=2.2)


def bar(c, x, y, w, h, color, k=0.55, dash="solid"):
    """A bar with its foot at (x, y) in the middle; h may be negative."""
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], closed=True, color=color, fill=tint(color, k), width=0.9, dash=dash)


def electron(c, x, y, r=0.13, col=TOTAL, fill="white"):
    c.circle((x, y), r, n=40, color=col, fill=fill, width=0.9)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=col, width=0.9)


def nucleus(c, x, y, r=0.16, words="+"):
    c.circle((x, y), r, n=40, color=None, fill=TOTAL)
    if words:
        c.text((x, y), words, pos="center", color="white", size="scriptsize", gap=0)


def spin(c, x, y, up=True, h=0.3, width=1.0, color=TOTAL):
    s = 1 if up else -1
    c.arrow((x, y - s * h), (x, y + s * h), color=color, width=width)


def loops(z, level):
    """The closed lines z = level of a table of numbers that is zero at its edge, as lists of points between 0 and 1 (marching squares)."""
    n = z.shape[0] - 1
    s = z > level
    cut = lambda a, b: (level - a) / (b - a)
    link = {}

    def edge(i, j, d):
        """The point on the edge from the corner (i, j) to the right (d = 0) or upward (d = 1)."""
        t = cut(z[i, j], z[i + 1, j]) if d == 0 else cut(z[i, j], z[i, j + 1])
        return ((i + t) / n, j / n) if d == 0 else (i / n, (j + t) / n)

    for i in range(n):
        for j in range(n):
            a, b, c, d = s[i, j], s[i + 1, j], s[i + 1, j + 1], s[i, j + 1]
            if a == b == c == d:
                continue
            hit = [e for e, on in (((i, j, 0), a != b), ((i + 1, j, 1), b != c), ((i, j + 1, 0), c != d), ((i, j, 1), d != a)) if on]
            if len(hit) == 4 and a:                                # a saddle: the two corners inside are cut off, each for itself
                hit = [hit[3], hit[0], hit[1], hit[2]]
            for p, q in zip(hit[::2], hit[1::2]):
                link.setdefault(p, []).append(q)
                link.setdefault(q, []).append(p)
    out = []
    while link:
        start = next(iter(link))
        way, last, now = [start], None, start
        while True:
            nxt = [q for q in link[now] if q != last]
            step = nxt[0] if nxt else link[now][0]
            if step == start:
                break
            way.append(step)
            last, now = now, step
        for p in way:
            del link[p]
        out.append([edge(*p) for p in way])
    return out


# ------------------------------------------------------------------------------------------------ pieces of this chapter
def hatched(c, x, y, w, h, color=ONE, step=0.16):
    """A bar with thin lines across it, for one determinant; h may be negative."""
    lo, hi = min(y, y + h), max(y, y + h)
    bar(c, x, y, w, h, color, 0.8)
    t = lo + step / 2
    while t < hi - 0.02:
        c.segment((x - w / 2, t), (x + w / 2, t), color=color, width=0.5)
        t += step


def level(c, x, y, w, words="", color=INK, side="right", n=0, dash="solid"):
    """A level with n electrons as arrows."""
    c.segment((x - w / 2, y), (x + w / 2, y), color=color, width=1.6, dash=dash)
    for i in range(n):
        spin(c, x + (0.24 * (i - (n - 1) / 2) if n > 1 else 0), y + 0.02, i % 2 == 0, 0.24, 0.9)
    if words:
        text(c, x + (w / 2 if side == "right" else -w / 2), y, words, INK, side, gap=4)


def key(c, x, y, kind, words, color, length=0.75):
    """A line and its name."""
    c.segment((x, y), (x + length, y), color=color, width=1.9, dash=kind)
    text(c, x + length, y, words, INK, "right", gap=4)


def rows_of(c, x, y, widths, rows, head=None, dy=0.62, first=None):
    """A table of words: (x, y) is its upper left corner; each cell is a word or a list of lines."""
    X = [x]
    for w in widths:
        X.append(X[-1] + w)
    c.segment((x, y), (X[-1], y), color=INK, width=0.9)
    if head:
        for j, h in enumerate(head):
            text(c, X[j] + 0.12, y - 0.32, h, first or INK, "right", gap=0, size="small")
        y -= 0.64
        c.segment((x, y), (X[-1], y), color=INK, width=0.6)
    for r in rows:
        lines = max(len(v) if isinstance(v, list) else 1 for v in r)
        h = 0.2 + 0.42 * lines if lines > 1 else dy
        for j, v in enumerate(r):
            v = v if isinstance(v, list) else [v]
            for i, t in enumerate(v):
                text(c, X[j] + 0.12, y - h / 2 + 0.42 * ((len(v) - 1) / 2 - i), t, INK, "right", gap=0)
        y -= h
        c.segment((x, y), (X[-1], y), color=WALL, width=0.4)
    c.segment((x, y), (X[-1], y), color=INK, width=0.9)
    return y


def cloud(c, x, y, r, color=SQUARE, n=9, deep=0.45, flat=1.0):
    """A round cloud, darker in the middle."""
    for i in range(n):
        k = 1 - i / n
        c.path([(x + r * k * math.cos(t), y + flat * r * k * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 61)[:-1]], closed=True, color=None,
               fill=tint(color, 0.95 - (0.95 - deep) * i / (n - 1)), layer=BACK)


def contours(c, z, box, color, deep=(0.8, 0.62, 0.42), levels=(0.12, 0.3, 0.6), edge=0.8):
    """Filled closed lines of a table of numbers that is zero at its edge, in the box (x0, y0, width, height); the levels are shares of the table's scale 1."""
    x0, y0, w, h = box
    for k, v in zip(deep, levels):
        for way in loops(z, v):
            c.path([(x0 + w * a, y0 + h * b) for a, b in way], closed=True, color=color if v == levels[0] else None, fill=tint(color, k), width=edge, layer=FILL)


def ways(m, n):
    """The number of determinants of n electrons, half up and half down, in m orbitals."""
    return math.comb(m, n // 2) ** 2


def two_by_two(e1, e2, k):
    d = (e2 - e1) / 2
    root = math.hypot(d, k)
    return (e1 + e2) / 2 - root, (1 - d / root) / 2


assert ways(24, 10) == 1806590016 and ways(4, 2) == 16 and ways(8, 4) == 784
assert abs(two_by_two(-1.1167, 0.4607, 0.1812)[0] + 1.1373) < 1e-4


# ------------------------------------------------------------------------------------------------ bars and curves of the calculations
def name(molecule):
    """The formula of a molecule in math."""
    return {"H2": r"$\mathrm{H_2}$", "N2": r"$\mathrm{N_2}$", "O2": r"$\mathrm{O_2}$", "F2": r"$\mathrm{F_2}$", "Cl2": r"$\mathrm{Cl_2}$"}.get(molecule, rf"$\mathrm{{{molecule}}}$")


def number(v, digits=1):
    """A number with a true minus sign."""
    s = f"{abs(v):.{digits}f}"
    return s if float(s) == 0 or v > 0 else rf"$-{s}$"


def bonds():
    """For each molecule the depth of the valley in eV and the length in pm: one determinant, coupled clusters, measured."""
    true = {r["molecule"]: r for r in read("measured")}
    return {r["molecule"]: {"depth": (r["D_one_eV"], r["D_cc_eV"], true[r["molecule"]]["depth_eV"]),
                            "length": (r["R_one_pm"], r["R_cc_pm"], true[r["molecule"]]["length_pm"])} for r in read("bonds")}


def three(c, f, x, w, values, digits=1, which=(0, 1, 2)):
    """Bars side by side for one determinant (thin lines), a better method and the measurement, each with its number."""
    for j, i in enumerate(which):
        p, q = f(x + j * w * 1.12, 0), f(x + j * w * 1.12, values[i])
        width = w * f.kx
        if i == 0:
            hatched(c, *p, width, q[1] - p[1])
        else:
            bar(c, *p, width, q[1] - p[1], BETTER if i == 1 else TRUE, 0.45 if i == 1 else 0.35)
        text(c, *q, number(values[i], digits), INK, "above" if values[i] > 0 else "below", gap=2)


def legend(c, x, y, which=(0, 1, 2), gap=0.5):
    """The names of the three kinds of bars in one line."""
    words = ("one determinant", "coupled clusters", "measured")
    for i in which:
        if i == 0:
            hatched(c, x + 0.2, y - 0.14, 0.4, 0.28, step=0.1)
        else:
            bar(c, x + 0.2, y - 0.14, 0.4, 0.28, BETTER if i == 1 else TRUE, 0.45 if i == 1 else 0.35)
        text(c, x + 0.5, y, words[i], INK, "right", gap=0)
        x += 0.5 + (2.75, 2.7, 1.6)[i] + gap
