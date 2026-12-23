"""Shared by the figures of Q1, Chapter 6: the plane of two electrons, the hole, magnets and spins, and atoms with all electrons in 1s.

A positive part of a function is blue with a full line, a negative part is orange with a broken line. A chance is purple: a full line for the
minus kind, a broken line for the plus kind, a dotted grey line for a product with names. The numbers of the text are checked here with an `assert`.
"""

import csv
import math
import os

import numpy as np
from _q1 import GREY, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, STRUT, TOTAL, page, tint

from chb.figlib import BACK, FILL, FULL, WIDE
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SMALL, INK, WALL = "footnotesize", "#1F2328", "#64748B"
MOST = 4.8                                                        # inches, for a block of 0.9 of the text
HARTREE = 27.211386                                               # eV
RYDBERG = HARTREE / 2
BOX = 0.376030                                                    # h^2/(8 m_e) in eV nm^2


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


# ------------------------------------------------------------------------------------------------ two electrons in a box
def psi(j, x):
    """The state j of a flat box of the length 1."""
    return math.sqrt(2) * np.sin(j * np.pi * np.asarray(x, dtype=float))


def pair(kind, a, b):
    """The function of two electrons in the states a and b: 0 with names, +1 the plus kind, -1 the minus kind."""
    if kind == 0:
        return lambda x, y: psi(a, x) * psi(b, y)
    return lambda x, y: (psi(a, x) * psi(b, y) + kind * psi(b, x) * psi(a, y)) / math.sqrt(2)


def _grid(n):
    x = (np.arange(n) + 0.5) / n
    return np.meshgrid(x, x, indexing="ij")


def averages(kind, a=1, b=2, n=1000):
    """The chance to be nearer than a tenth, and the average distance."""
    x, y = _grid(n)
    p, d = pair(kind, a, b)(x, y) ** 2 / n ** 2, np.abs(x - y)
    edge = np.clip((0.1 - d) * n + 0.5, 0, 1)
    return float((p * edge).sum()), float((p * d).sum())


NEAR = [averages(k) for k in (0, 1, -1)]
assert [round(a, 3) for a, _ in NEAR] == [0.200, 0.384, 0.016]
assert [round(b, 3) for _, b in NEAR] == [0.270, 0.157, 0.383]


def second(kind, first, a=1, b=2):
    """The chance for the second electron, for each length, when the first one was found at `first`."""
    f = pair(kind, a, b)
    xs = (np.arange(4000) + 0.5) / 4000
    norm = float(np.mean(f(first, xs) ** 2))
    return lambda y: float(f(first, y) ** 2 / norm)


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


def plane(c, x, y, size, fn, top=None, heights=(0.12, 0.35, 0.6, 0.85), diagonal=True, words=True, n=72, ticks=False):
    """The function of two electrons on its square: (x, y) is the lower left corner in cm. Lines of equal height, blue and full or orange and broken."""
    at = lambda p: (x + size * p[0], y + size * p[1])
    c.path([at(p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], closed=True, color=None, fill="white", layer=BACK)
    if fn is not None:
        g = np.linspace(0, 1, n + 1)
        z = fn(*np.meshgrid(g, g, indexing="ij")) + 0.0
        z[0, :] = z[-1, :] = z[:, 0] = z[:, -1] = 0.0
        top = top or float(np.abs(z).max())
        for sign, col, dash in ((1, PLUS, "solid"), (-1, MINUS, "dashed")):
            for i, h in enumerate(heights):
                for way in loops(sign * z, h * top + 1e-7):
                    c.path([at(p) for p in way], closed=True, color=col, fill=tint(col, 0.86 - 0.17 * i), width=0.9 if i else 0.7, dash=dash, layer=FILL)
    if diagonal:
        c.segment(at((0, 0)), at((1, 1)), color=GREY, width=0.7, dash="dotted")
    c.path([at(p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], closed=True, color=INK, width=0.9)
    if words:
        text(c, x + size / 2, y, "electron 1", INK, "below", gap=3)
        turned(c, x, y + size / 2, "electron 2")
    return at


def density(c, f, g, color=SQUARE, dash="solid", width=1.8, n=241, fill=False):
    """A chance over the box as a curve in the frame f."""
    xs = np.linspace(0, 1, n)
    if fill:
        area(c, f, [(0, 0)] + [(x, g(x)) for x in xs] + [(1, 0)], color)
    c.path([f(x, g(x)) for x in xs], color=color, width=width, dash=dash)


def held(c, f, x, top, words="", pos="above", r=0.15):
    """The first electron on the floor of the box, and a line above it: here it was found."""
    c.segment(f(x, 0) + np.array([0, r + 0.02]), f(x, top), color=KINETIC, width=0.9, dash="dashed")
    electron(c, *f(x, 0), r, KINETIC)
    if words:
        text(c, *f(x, top), words, KINETIC, pos, gap=3)


def base(c, f, ticks=(0, 0.5, 1), words="place of the second electron", unit=True, up=None):
    """The floor and the two walls of a box under a chance."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    c.segment(f(x0, 0), f(x1, 0), color=INK, width=0.9)
    for x in (0, 1):
        c.segment(f(x, 0), f(x, y1), color=WALL, width=1.4)
    for t in ticks:
        if t in (0, 0.5, 1):                                    # at other places an electron stands on the floor
            c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), "0" if t == 0 else ("L" if t == 1 else f"{t:g}L"), pos="below", size=SMALL, gap=3)
    if words:
        text(c, *(f((x0 + x1) / 2, 0) - np.array([0, 0.42])), words, INK, "below", gap=2)
    if up:
        text(c, *f(0, y1), up, INK, "above right", gap=2)


# ------------------------------------------------------------------------------------------------ tables of numbers
def table(c, x, y, rows_of, rows=(), cols=(), dx=0.62, dy=0.68, size="normalsize"):
    """A determinant with its middle at (x, y). Marked rows or columns stand on a red ground."""
    n = len(rows_of)
    w, h = n * dx / 2, n * dy / 2
    X, Y = (lambda j: x + (j - (n - 1) / 2) * dx), (lambda i: y - (i - (n - 1) / 2) * dy)
    for i in rows:
        c.rounded_rect(x - w + 0.03, Y(i) - 0.28, x + w - 0.03, Y(i) + 0.28, 0.08, color=None, fill=tint(KINETIC, 0.82), width=0.5, layer=BACK)
    for j in cols:
        c.rounded_rect(X(j) - 0.44 * dx, y - h + 0.02, X(j) + 0.44 * dx, y + h - 0.02, 0.08, color=None, fill=tint(KINETIC, 0.82), width=0.5, layer=BACK)
    for i, r in enumerate(rows_of):
        for j, v in enumerate(r):
            text(c, X(j), Y(i), str(v), INK, size=size, gap=0)
    for s in (-1, 1):
        c.segment((x + s * (w + 0.08), y - h), (x + s * (w + 0.08), y + h), color=INK, width=1.0)


# ------------------------------------------------------------------------------------------------ magnets
def share(degrees):
    """The chance of "up" when the magnet is turned by so many degrees."""
    return math.cos(math.radians(degrees) / 2) ** 2


assert [round(1000 * share(a)) for a in (60, 90, 120)] == [750, 500, 250]


def magnet(c, x, y, degrees, w=1.5, h=1.5, name=None):
    """A magnet as a box with the direction of its question. Its two ways out are at the upper and the lower third."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=INK, fill=tint(WALL, 0.84), width=1.0)
    a, r = math.radians(degrees), 0.42
    d = (r * math.sin(a), r * math.cos(a))
    c.arrow((x - d[0], y - d[1]), (x + d[0], y + d[1]), color=KINETIC, width=1.5)
    if name:
        text(c, x, y + h / 2, name, INK, "above", gap=3)


def beam(c, p, q, width=1.6, color=SQUARE, dash="solid"):
    c.path([p, q], color=color, width=width, dash=dash, arrow="->")


def stop(c, x, y, h=0.36):
    """A plate that stops a beam."""
    c.segment((x, y - h / 2), (x, y + h / 2), color=INK, width=2.6)


# ------------------------------------------------------------------------------------------------ atoms with all electrons in 1s
def crowd(z, n):
    """The charge that is felt, and the energy in eV, of n electrons in one 1s orbital (eq:spi-all-in-1s)."""
    zeta = z - 5 / 16 * (n - 1)
    return zeta, -n * zeta ** 2 * RYDBERG


def first_price(z):
    return crowd(z, z - 1)[1] - crowd(z, z)[1]


def hill(z, n):
    return 52.918 / crowd(z, n)[0]


assert [round(first_price(z), 1) for z in (1, 2, 3, 4, 18)] == [13.6, 23.1, 33.7, 45.5, 333.4]
assert [round(-crowd(z, z)[1], 1) for z in (2, 3, 4)] == [77.5, 230.2, 510.4] and round(hill(3, 3)) == 22 and round(hill(18, 18)) == 4


def read(name):
    with open(os.path.join(ROOT, "data", "Q1", "ionization-energies", "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def prices():
    """The measured ionization energies: symbol to a list in eV."""
    out = {}
    for r in read("ionization"):
        out.setdefault(r["symbol"], []).append(float(r["energy_eV"]))
    return out


__all__ = ["BACK", "BOX", "FILL", "FULL", "GREY", "HARTREE", "INK", "KINETIC", "MINUS", "MOST", "NEAR", "PLUS", "POTENTIAL", "ROOT", "RYDBERG", "SMALL", "SQUARE",
           "TOTAL", "WALL", "WIDE", "area", "averages", "bar", "base", "beam", "cross", "crowd", "density", "electron", "first_price", "frame", "held", "hill",
           "loops", "magnet", "math", "np", "nucleus", "page", "pair", "pl", "plane", "prices", "psi", "read", "second", "share", "spin", "stop", "table", "text", "tint", "turned"]
