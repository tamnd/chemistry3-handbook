"""Shared by the figures of Q1, Chapter 2: boxes with hard and soft walls, waves with two signs, and the four dyes.

A positive part of a function is blue with a full line, a negative part is orange with a dashed line. The square of a function is purple.
The energy axis has the unit eV and the length axis nm. The numbers of the text are checked here and in the programs with an `assert`.
"""

import csv
import math
import os

import numpy as np
from _q1 import GREY, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, TOTAL, page, tint

from chb.figlib import BACK, FILL, FULL, WIDE
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SMALL, INK, WALL, NIGHT = "footnotesize", "#1F2328", "#64748B", "#0B1020"
MOST = 4.8                                                        # inches, for a block of 0.9 of the text
HBAR2 = 0.0380998                                                 # hbar^2/(2 m_e) in eV nm^2
BOX = math.pi ** 2 * HBAR2                                        # h^2/(8 m_e) in eV nm^2
HC = 1239.842                                                     # eV nm
assert round(BOX, 3) == 0.376 and round(1 / HBAR2, 2) == 26.25


# ------------------------------------------------------------------------------------------------ words and lines
def text(c, x, y, words, color=INK, pos="center", **kw):
    """Words at a point; "$...$" inside them is math."""
    kw.setdefault("size", SMALL)
    c.text((x, y), words, pos=pos, color=color, **kw)


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def area(c, f, pts, color, k=0.85):
    """A filled piece of a graph, without an edge."""
    c.path([f(*p) for p in pts], closed=True, color=None, fill=tint(color, k), layer=FILL)


def under(c, f, g, a, b, color=SQUARE, k=0.8, n=160):
    """The area between the curve g and the axis, from a to b."""
    xs = np.linspace(a, b, n)
    area(c, f, [(a, 0)] + [(x, g(x)) for x in xs] + [(b, 0)], color, k)


def wave(c, pts, base, width=1.7, fill=True, k=0.82):
    """A function as points of the drawing around the height `base`: blue and full above it, orange and dashed below it."""
    pts = [tuple(map(float, p)) for p in pts]
    runs, now = [], [pts[0]]
    for p, q in zip(pts, pts[1:]):
        a, b = p[1] - base, q[1] - base
        if a * b < 0:
            t = a / (a - b)
            m = (p[0] + t * (q[0] - p[0]), base)
            runs.append([*now, m])
            now = [m]
        now.append(q)
        if abs(b) < 1e-9 and len(now) > 1:
            runs.append(now)
            now = [q]
    runs.append(now)
    for r in runs:
        up = max(r, key=lambda p: abs(p[1] - base))[1] > base
        col = PLUS if up else MINUS
        if len(r) < 2:
            continue
        if fill:
            c.path([(r[0][0], base), *r, (r[-1][0], base)], closed=True, color=None, fill=tint(col, k), layer=FILL)
        c.path(r, color=col, width=width, dash="solid" if up else "dashed")


def hard(c, x0, x1, y0, y1, w=0.28, bottom=True):
    """The two hard walls of a box between x0 and x1, in units of the drawing."""
    for a, b in ((x0 - w, x0), (x1, x1 + w)):
        block(c, a, y0, b, y1)
    if bottom:
        c.segment((x0, y0), (x1, y0), color=WALL, width=1.0)


def block(c, x0, y0, x1, y1, step=0.24, k=0.82):
    """A wall: a grey piece with hatching."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(WALL, k), layer=BACK)
    n = int((x1 - x0 + y1 - y0) / step) + 1
    for i in range(1, n):
        s = i * step
        a = (x0 + s, y0) if s <= x1 - x0 else (x1, y0 + s - (x1 - x0))
        b = (x0, y0 + s) if s <= y1 - y0 else (x0 + s - (y1 - y0), y1)
        c.path([a, b], color=tint(WALL, 0.45), width=0.4, layer=BACK)


def electron(c, x, y, r=0.13, col=TOTAL):
    c.circle((x, y), r, n=40, color=col, fill="white", width=0.9)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=col, width=0.9)


def pair(c, x, y, n=2, h=0.3, gap=0.13):
    """One or two electrons of a level as arrows, up and down."""
    for k in range(n):
        d = (-gap if k == 0 else gap) if n == 2 else 0.0
        s = 1 if k == 0 else -1
        c.arrow((x + d, y - s * h), (x + d, y + s * h), color=TOTAL, width=1.0)


def cross(c, x0, y0, x1, y1):
    """A wrong picture is crossed out, as in the other volumes."""
    c.segment((x0, y0), (x1, y1), color=KINETIC, width=2.2)
    c.segment((x0, y1), (x1, y0), color=KINETIC, width=2.2)


def upright(c, f, ticks, words=r"\mathrm{energy}", unit=r"\mathrm{eV}", grid=True, at=None, over=0.3):
    """The axis of the energy at the left of a frame, with its ticks and with light lines across."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    at = x0 if at is None else at
    c.path([f(at, y0), f(at, y1) + np.array([0, over])], color=INK, width=0.5, arrow="->", layer=BACK)
    for t in ticks:
        if grid:
            c.path([f(x0, t), f(x1, t)], color="light", width=0.4, layer=BACK)
        c.tick(f(at, t), (1, 0))
        c.label(f(at, t), f"{t:g}", pos="left", size=SMALL, gap=2.6, tick=True)
    c.label(f(at, y1) + np.array([0, over]), words + (rf"\;({unit})" if unit else ""), pos="right", gap=4)


# ------------------------------------------------------------------------------------------------ boxes and wells
def level(j, length=1.0):
    """The level j of a box with hard walls in eV."""
    return BOX * j * j / length ** 2


def psi(j, x, length=1.0):
    return math.sqrt(2 / length) * math.sin(j * math.pi * x / length)


def chance(j, a, b):
    """The chance to find the electron between the parts a and b of the length."""
    g = lambda u: u - math.sin(2 * math.pi * j * u) / (2 * math.pi * j)
    return g(b) - g(a)


assert [round(chance(1, 1 / 3, 2 / 3), 3), round(chance(30, 1 / 3, 2 / 3), 3)] == [0.609, 0.333]
assert [round(level(j), 3) for j in (1, 2, 3, 4)] == [0.376, 1.504, 3.384, 6.016]


def shoot(energy, v, x0, x1, start=(0.0, 1.0), n=4000):
    """The function that begins at x0 with the height and the slope `start`, in n small steps (midpoint rule)."""
    h = (x1 - x0) / n
    y, s = start
    xs, ys = [x0], [y]
    for i in range(n):
        x = x0 + i * h
        g = lambda u, w: -(energy - v(u)) / HBAR2 * w
        ym, sm = y + h / 2 * s, s + h / 2 * g(x, y)
        y, s = y + h * sm, s + h * g(x + h / 2, ym)
        xs.append(x + h)
        ys.append(y)
    return np.array(xs), np.array(ys)


def soft_levels(width, high):
    """The levels of a well with walls of the height `high`, as pairs (energy, even?)."""
    out = []
    k = lambda e: math.sqrt(e / HBAR2)
    q = lambda e: math.sqrt((high - e) / HBAR2)
    even = lambda e: k(e) * math.sin(k(e) * width / 2) - q(e) * math.cos(k(e) * width / 2)
    odd = lambda e: k(e) * math.cos(k(e) * width / 2) + q(e) * math.sin(k(e) * width / 2)
    for g, name in ((even, True), (odd, False)):
        es = np.linspace(1e-6, high - 1e-9, 4001)
        for a, b in zip(es, es[1:]):
            if g(a) * g(b) < 0:
                for _ in range(60):
                    m = (a + b) / 2
                    a, b = (a, m) if g(a) * g(m) <= 0 else (m, b)
                out.append((float(a), name))
    return sorted(out)


def soft(width, high, number):
    """The function of the level `number` (1, 2, ...) of a soft well with its middle at 0, with area one."""
    e, even = soft_levels(width, high)[number - 1]
    k, q, a = math.sqrt(e / HBAR2), math.sqrt((high - e) / HBAR2), width / 2
    edge = math.cos(k * a) if even else math.sin(k * a)

    def f(x):
        u = abs(x)
        y = (math.cos(k * u) if even else math.sin(k * u)) if u <= a else edge * math.exp(-q * (u - a))
        return y if even or x >= 0 else -y

    xs = np.linspace(-a - 3, a + 3, 6001)
    norm = math.sqrt(sum(f(x) ** 2 for x in xs) * (xs[1] - xs[0]))
    return e, lambda x: f(x) / norm


def pencil(energy, x1=1.0, s=0.05, width=1.0, high=5.0):
    """The rule of the pencil (eq:box-pencil-rule) from the middle of a soft well, where the curve is flat: places and heights."""
    v = lambda x: 0.0 if x < width / 2 - 1e-9 else high if x > width / 2 + 1e-9 else high / 2
    k = 26.25 * s * s                                              # 2 m/hbar^2 as the text has it
    xs, ys, change = [0.0], [1.0], 0.0
    for i in range(round(x1 / s)):
        change += (0.5 if i == 0 else 1.0) * k * (v(i * s) - energy) * ys[-1]
        xs.append((i + 1) * s)
        ys.append(ys[-1] + change)
    return xs, ys


SOFT = [e for e, _ in soft_levels(1.0, 5.0)]
assert [round(e, 3) for e in SOFT] == [0.272, 1.077, 2.379, 4.059]


# ------------------------------------------------------------------------------------------------ the four dyes
def read(name):
    with open(os.path.join(ROOT, "data", "Q1", "cyanine-dyes", "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


DYES = [(int(r["electrons"]), float(r["wavelength_nm"])) for r in read("thiacyanines")]
SEEN = ("#E7BE14", "#9A2A8C", "#1B8E9A", "#DDE7E4")              # what is left for the eye, drawn
LOOKS = ("yellow", "purple", "blue-green", "nearly pale")


def kuhn(n, more=0.0):
    """The wavelength in nm of a dye with n electrons in a box of n bonds and a piece of `more` nm."""
    return HC * (n * 0.139 + more) ** 2 / (BOX * (n + 1))


assert [round(kuhn(n)) for n, _ in DYES] == [328, 453, 579, 706]
assert [round(kuhn(n, 0.095) - m) for n, m in DYES] == [-16, -23, 11, 30]


def light(w):
    """A colour for the light of the wavelength w in nm: a usual approximation, dark outside of what the eye sees."""
    if w < 440:
        r, g, b = (440 - w) / 60, 0.0, 1.0
    elif w < 490:
        r, g, b = 0.0, (w - 440) / 50, 1.0
    elif w < 510:
        r, g, b = 0.0, 1.0, (510 - w) / 20
    elif w < 580:
        r, g, b = (w - 510) / 70, 1.0, 0.0
    elif w < 645:
        r, g, b = 1.0, (645 - w) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    s = 1.0 if 420 <= w <= 680 else max(0.0, 0.25 + 0.75 * ((w - 380) / 40 if w < 420 else (780 - w) / 100))
    return "#" + "".join(f"{round(255 * (max(0.0, min(1.0, v)) * s) ** 0.8):02X}" for v in (r, g, b))


def chain(c, x, y, carbons, b=0.36, col=INK, width=1.3, cloud=False):
    """The chain N, carbons, N as a zigzag with its middle at (x, y). Gives back the points."""
    n = carbons + 2
    dx, dy = b * math.cos(math.radians(30)), b * math.sin(math.radians(30))
    pts = [(x + dx * (i - (n - 1) / 2), y + (dy / 2 if i % 2 else -dy / 2)) for i in range(n)]
    if cloud:
        a, z, r = pts[0][0] - dx, pts[-1][0] + dx, 0.34
        c.rounded_rect(a, y - r, z, y + r, r * 0.95, color=None, fill=tint(PLUS, 0.84), layer=BACK)
    for i in range(n - 1):
        p, q = np.array(pts[i]), np.array(pts[i + 1])
        lo, hi = (0.42 if i == 0 else 0), (0.42 if i == n - 2 else 0)
        c.segment(p + lo * (q - p), q - hi * (q - p), color=col, width=width)
    for p in (pts[0], pts[-1]):
        c.text(p, "N", pos="center", gap=0, color=PLUS, size=SMALL)
    return pts


def glass(c, x, y, w, h, colour, full=0.78):
    """A straight glass of a liquid, its foot at the middle (x, y)."""
    a, b = x - w / 2, x + w / 2
    c.path([(a + 0.06, y + 0.07), (b - 0.06, y + 0.07), (b - 0.06, y + full * h), (a + 0.06, y + full * h)], closed=True, color=None, fill=colour, layer=FILL)
    c.path([(a + 0.16, y + 0.2), (a + 0.28, y + 0.2), (a + 0.28, y + full * h - 0.12), (a + 0.16, y + full * h - 0.12)], closed=True, color=None,
           fill=tint(colour, 0.55), layer=FILL)
    c.path([(a, y + h), (a, y), (b, y), (b, y + h)], color=GREY, width=1.1)
    c.segment((a + 0.06, y + full * h), (b - 0.06, y + full * h), color=GREY, width=0.6)


__all__ = ["BACK", "BOX", "DYES", "FILL", "FULL", "GREY", "HBAR2", "HC", "INK", "KINETIC", "LOOKS", "MINUS", "MOST", "NIGHT", "PLUS", "POTENTIAL", "ROOT",
           "SEEN", "SMALL", "SOFT", "SQUARE", "TOTAL", "WALL", "WIDE", "area", "block", "chain", "chance", "cross", "electron", "frame", "glass", "hard", "kuhn", "level",
           "light", "math", "np", "page", "pair", "pencil", "pl", "psi", "read", "shoot", "soft", "soft_levels", "text", "tint", "under", "upright", "wave"]
