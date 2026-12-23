"""Shared by the figures of Q1, Chapter 8: two electrons at one nucleus.

The cost of motion is red, the pull of the nucleus is dark green, the push between the electrons is orange, and their sum is black.
A cloud (a density or a chance) is purple, and it is darker where the electron is found more often. Energies are in hartree or in eV, and lengths
are in bohr or in pm. The energies of the trial functions are computed here again, and the numbers of the text are checked with an `assert`.
"""

import csv
import math
import os

import numpy as np
from _q1 import GREY, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, TOTAL, page, tint

from chb.figlib import BACK, FILL, FULL
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SMALL, INK, NIGHT, GAIN = "footnotesize", "#1F2328", "#0B1020", "#15803D"
PUSH = MINUS                                                      # here the orange is the push, not a sign
W80, W85, MOST, NEAR, NEXT = 4.25, 4.5, 4.8, 5.05, 5.16          # inches, for blocks of 0.8, 0.85, 0.9, 0.95 and 0.97 of the text
EH, BOHR, RYD = 27.211386, 52.9177, 13.605693                     # eV, pm, eV
FIRST, SECOND = 24.587389, 54.417766                              # eV, the two prices of helium
SEEN = -(FIRST + SECOND)
assert round(SEEN, 3) == -79.005


# ------------------------------------------------------------------------------------------------ words, lines, areas
def text(c, x, y, words, color=INK, pos="center", **kw):
    """Words at a point; "$...$" inside them is math."""
    kw.setdefault("size", SMALL)
    c.text((x, y), words, pos=pos, color=color, **kw)


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def area(c, f, pts, color, k=0.85):
    """A filled piece of a graph, without an edge."""
    c.path([f(*p) for p in pts], closed=True, color=None, fill=tint(color, k), layer=FILL)


def under(c, f, g, a, b, color=SQUARE, k=0.8, n=160, low=None):
    """The area between the curve g and the axis (or the curve `low`), from a to b."""
    xs = np.linspace(a, b, n)
    base = (lambda x: 0.0) if low is None else low
    area(c, f, [(x, g(x)) for x in xs] + [(x, base(x)) for x in xs[::-1]], color, k)


def level(c, x0, x1, y, color=TOTAL, width=2.0, dash="solid"):
    c.segment((x0, y), (x1, y), color=color, width=width, dash=dash)


def bar(c, x, y0, y1, w=0.5, color=TOTAL, k=0.35):
    """A bar from the height y0 to y1 with its middle at x."""
    c.path([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1), (x - w / 2, y1)], closed=True, color=color, width=0.7, fill=tint(color, k), layer=FILL)


def upright(c, f, ticks, words=r"\mathrm{energy}", unit=r"\mathrm{eV}", grid=True, over=0.3, form="{:g}"):
    """The axis of the energy at the left of a frame, with its ticks and with light lines across."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    c.path([f(x0, y0), f(x0, y1) + np.array([0, over])], color=INK, width=0.5, arrow="->", layer=BACK)
    for t in ticks:
        if grid:
            c.path([f(x0, t), f(x1, t)], color="light", width=0.4, layer=BACK)
        c.tick(f(x0, t), (1, 0))
        c.label(f(x0, t), form.format(t), pos="left", size=SMALL, gap=2.6, tick=True)
    c.label(f(x0, y1) + np.array([0, over]), words + (rf"\;({unit})" if unit else ""), pos="right", gap=4)


def cross(c, x0, y0, x1, y1):
    """A wrong picture is crossed out, as in the other volumes."""
    c.segment((x0, y0), (x1, y1), color=KINETIC, width=2.2)
    c.segment((x0, y1), (x1, y0), color=KINETIC, width=2.2)


def cards(c, height, width, y0=0.3, top=0.6):
    """The two frames of a wrong idea and the right one; gives the left edges and the inner width."""
    w = (2.54 * width - 0.8) / 2
    for x0, col, words in ((0.2, KINETIC, "not this"), (0.6 + w, GAIN, "but this")):
        c.rounded_rect(x0, y0, x0 + w, 2.54 * height - top - 0.1, 0.2, color=col, width=1.3)
        text(c, x0 + w / 2, 2.54 * height - top / 2 - 0.05, words, col)
    return (0.2, 0.6 + w), w


# ------------------------------------------------------------------------------------------------ nuclei, electrons, clouds
def nucleus(c, x, y, n=2, r=0.13):
    """The protons of a nucleus as dark balls with a plus. The neutrons are left out."""
    places = {1: [(0, 0)], 2: [(-0.92, 0), (0.92, 0)], 3: [(-0.92, -0.55), (0.92, -0.55), (0, 1.0)]}[n]
    for dx, dy in places:
        p = (x + dx * r, y + dy * r)
        c.circle(p, r, n=40, color="white", fill=NIGHT, width=0.5)
        c.segment((p[0] - 0.5 * r, p[1]), (p[0] + 0.5 * r, p[1]), color="white", width=0.7)
        c.segment((p[0], p[1] - 0.5 * r), (p[0], p[1] + 0.5 * r), color="white", width=0.7)


def electron(c, x, y, r=0.15, col=TOTAL, name=None):
    """An electron: a white ball with a minus, or with its number."""
    c.circle((x, y), r, n=40, color=col, fill="white", width=1.0)
    if name:
        text(c, x, y, name, INK, size="scriptsize", gap=0)
    else:
        c.segment((x - 0.5 * r, y), (x + 0.5 * r, y), color=col, width=1.0)


def cloud(c, x, y, zeta, scale, far=0.02, color=SQUARE, dark=0.25, n=16, light=0.96):
    """A cloud exp(-2 zeta r) at (x, y): rings from the outside to the middle, each a step darker. `scale` is centimetres for one bohr, and `light` is the tint of the last ring."""
    for i in range(n):
        s = far ** (1 - i / n)                                    # the density at this ring as a part of the greatest
        r = -math.log(s) / (2 * zeta) * scale
        c.circle((x, y), r, n=90, color=None, fill=tint(color, light - (light - dark) * (i / (n - 1)) ** 1.15), layer=FILL)


# ------------------------------------------------------------------------------------------------ one cloud and what it does
def inside(x):
    """The share of a cloud that is nearer than x = zeta r (eq:hli-cloud-charge)."""
    return 1 - (1 + 2 * x + 2 * x * x) * math.exp(-2 * x)


def potential(x):
    """The energy of a second electron in the cloud, in units of zeta (eq:hli-cloud-potential)."""
    return 1.0 if x < 1e-6 else 1 / x - (1 + 1 / x) * math.exp(-2 * x)


def radial(r, zeta):
    """The chance for each bohr of distance."""
    return 4 * zeta ** 3 * r * r * math.exp(-2 * zeta * r)


assert round(inside(1), 2) == 0.32 and round(inside(2), 2) == 0.76
assert round(3 - 2 * inside(2.6875), 2) == 1.19


# ------------------------------------------------------------------------------------------------ the energies of the trial functions
def bills(zeta, z=2.0):
    """Motion, pull and push of the function with one size."""
    return zeta ** 2, -2 * z * zeta, 0.625 * zeta


def pair(a, b, z):
    """Norm, motion and the sum of pull and push for exp(-a r1 - b r2) + exp(-b r1 - a r2), without the common factor."""
    s = lambda p, q: 8 * math.pi / (p + q) ** 3
    t = lambda p, q: p * q / 2 * s(p, q)
    v = lambda p, q: 4 * math.pi / (p + q) ** 2
    push = lambda p, q: 8 * math.pi / p ** 3 * (4 * math.pi / q ** 2 - 4 * math.pi / (p + q) ** 2 - 4 * math.pi * p / (p + q) ** 3)
    n = 2 * (s(a, a) * s(b, b) + s(a, b) ** 2)
    m = 2 * (t(a, a) * s(b, b) + t(b, b) * s(a, a) + 2 * t(a, b) * s(a, b))
    w = -2 * z * (v(a, a) * s(b, b) + v(b, b) * s(a, a) + 2 * v(a, b) * s(a, b)) + 2 * (push(2 * a, 2 * b) + push(a + b, a + b))
    return n, m, w


def split(x, z):
    """The lowest energy and the two sizes when (a - b)/(a + b) = x."""
    n, m, w = pair(1 + x, 1 - x, z)
    k = -w / (2 * m)
    return -w * w / (4 * m * n), k * (1 + x), k * (1 - x)


def knobs(t, z):
    """The lowest energy, the size and the number b of the function 1 + b r12 (eq:hli-two-knobs)."""
    n = 1 + 35 / 8 * t + 6 * t * t
    a = 1 + 25 / 8 * t + 4 * t * t
    b = z * (2 + 7.5 * t + 9 * t * t) - (0.625 + 2 * t + 35 / 16 * t * t)
    return -b * b / (4 * a * n), b / (2 * a), t * b / (2 * a)


def lowest(g, a, b):
    """The place of the lowest value of g between a and b."""
    for _ in range(80):
        p, q = a + 0.382 * (b - a), a + 0.618 * (b - a)
        a, b = (a, q) if g(p) < g(q) else (p, b)
    return (a + b) / 2


XHE, XH = (lowest(lambda x, z=z: split(x, z)[0], 0.05, 0.9) for z in (2, 1))
ZETA, B12 = knobs(lowest(lambda t: knobs(t, 2)[0], 0.01, 0.9), 2)[1:]
NONE, FIXED, SIZE, SPLIT, DIST = -4 * EH, -2.75 * EH, -(27 / 16) ** 2 * EH, split(XHE, 2)[0] * EH, knobs(B12 / ZETA, 2)[0] * EH
THREE, MANY = -2.902432 * EH, -2.9037237 * EH                     # computed with the program of the text: 3 and 50 terms
assert [round(e, 2) for e in (NONE, FIXED, SIZE, SPLIT, DIST, THREE)] == [-108.85, -74.83, -77.49, -78.25, -78.67, -78.98] and round(MANY, 3) == -79.014
assert [round(v, 3) for v in split(XHE, 2)[1:]] == [2.183, 1.189] and [round(v, 3) for v in (ZETA, B12)] == [1.85, 0.366]
HYDRIDE = (-(11 / 16) ** 2, split(XH, 1)[0], knobs(lowest(lambda t: knobs(t, 1)[0], 0.01, 1.5), 1)[0], -0.52774)
assert [round(e, 4) for e in HYDRIDE] == [-0.4727, -0.5133, -0.5088, -0.5277]


# ------------------------------------------------------------------------------------------------ the table
def read(name):
    with open(os.path.join(ROOT, "data", "Q1", "helium-like-ions", "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


IONS = [(r["ion"], int(r["z"]), float(r["ionization_eV"])) for r in read("ions")]


def price(z):
    """The price of the first electron in eV (eq:hli-row)."""
    return ((z - 5 / 16) ** 2 - z * z / 2) * EH


assert [round(e - price(z), 2) for _, z, e in IONS] == [1.52, 1.55, 1.58, 1.61, 1.67, 1.78, 1.96, 2.65, 24.07]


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


__all__ = ["B12", "BACK", "BOHR", "DIST", "EH", "FILL", "FIRST", "FIXED", "FULL", "GAIN", "GREY", "HYDRIDE", "INK", "IONS", "KINETIC", "MANY", "MINUS", "MOST", "NEAR",
           "NEXT", "NIGHT", "NONE", "PLUS", "POTENTIAL", "PUSH", "RYD", "SECOND", "SEEN", "SIZE", "SMALL", "SPLIT", "SQUARE", "THREE", "TOTAL", "W80", "W85", "XH", "XHE", "ZETA",
           "area", "bar", "bills", "cards", "cloud", "cross", "electron", "frame", "inside", "knobs", "level", "light", "lowest", "math", "np", "nucleus", "page", "pl", "potential",
           "price", "radial", "read", "split", "text", "tint", "under", "upright"]
