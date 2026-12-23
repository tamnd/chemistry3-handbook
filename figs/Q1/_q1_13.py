"""Shared by the figures of Q1, Chapter 13: the cards of integrals, the rounds, the clouds, and the drawings of tables and boxes.

The integrals and the rounds come from data/Q1/integral-cards, the large calculations from data/Q1/atoms-hf. The figures compare their
numbers with those that the text prints. Function 1 and its cloud are blue, function 2 orange, the product of the two violet. The six
pushes have a colour each. An energy of one determinant is blue, a measured one black, the way with all arrangements violet.
"""

import csv
import importlib.util
import math
from pathlib import Path

import numpy as np
from _q1 import GREY, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, STRUT, TOTAL, page, tint

from chb.figlib import BACK, FILL, FULL, MAIN, MARK
from chb.figlib import physics as pl

DATA = Path(__file__).resolve().parents[2] / "data" / "Q1"
_spec = importlib.util.spec_from_file_location("integral_cards", DATA / "integral-cards" / "fetch.py")
hf = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hf)

R = 1.4632
HEH, H2 = hf.card("HeH+", R), hf.card("H2", 1.4)
ONE, TWO, BOTH, GAIN = PLUS, MINUS, SQUARE, "#166534"
SIX = {"11|11": PLUS, "22|22": MINUS, "11|22": GAIN, "12|12": SQUARE, "11|12": KINETIC, "22|12": POTENTIAL}
EV = 27.211386


def rows(name):
    """The rows of a table of data/Q1/atoms-hf."""
    with open(DATA / "atoms-hf" / "extract" / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------------------- the rounds
def fock(v, p):
    p11, p12, p22 = p
    both = v["11|22"] - v["12|12"] / 2
    f11 = v["H11"] + p11 * v["11|11"] / 2 + p12 * v["11|12"] + p22 * both
    f22 = v["H22"] + p22 * v["22|22"] / 2 + p12 * v["22|12"] + p11 * both
    f12 = v["H12"] + p11 * v["11|12"] / 2 + p22 * v["22|12"] / 2 + p12 * (3 * v["12|12"] - v["11|22"]) / 2
    return f11, f12, f22


def energy(v, p):
    f = fock(v, p)
    return (p[0] * (v["H11"] + f[0]) + 2 * p[1] * (v["H12"] + f[1]) + p[2] * (v["H22"] + f[2])) / 2


def solve(v, p, upper=False):
    """The level, the coefficients and the new density of the lower (or the upper) orbital in the push of p."""
    s, (f11, f12, f22) = v["S"], fock(v, p)
    a, b, c = 1 - s * s, f11 + f22 - 2 * s * f12, f11 * f22 - f12 * f12
    root = math.sqrt(b * b - 4 * a * c)
    e = (b + root if upper else b - root) / (2 * a)
    k = -(f12 - e * s) / (f11 - e)
    c2 = 1 / math.sqrt(k * k + 2 * k * s + 1)
    return e, k * c2, c2, dens(k * c2, c2)


def dens(c1, c2, s=None):
    """The density of two electrons in one orbital. With s the orbital is normalized first."""
    n = 1 if s is None else c1 * c1 + c2 * c2 + 2 * c1 * c2 * s
    return 2 * c1 * c1 / n, 2 * c1 * c2 / n, 2 * c2 * c2 / n


def walk(v, p, n, new=1.0, upper=False):
    """The densities p of n rounds. Each round takes the part `new` of the new density."""
    out = [p]
    for _ in range(n - 1):
        q = solve(v, p, upper)[3]
        p = tuple(new * a + (1 - new) * b for a, b in zip(q, p, strict=True))
        out.append(p)
    return out


def at_first(v, p):
    """How many electrons are at the first atom."""
    return p[0] + p[1] * v["S"]


START = solve(HEH, (0, 0, 0))[3]
PATH = walk(HEH, START, 40)                    # PATH[0] is the cloud with which round 2 starts
END = PATH[-1]
assert [round(x, 4) for x in PATH[0]] == [1.7266, 0.2599, 0.0391] and round(energy(HEH, END) + 2 / R, 4) == -2.8607
assert round(at_first(HEH, END), 3) == 1.530

# the same with the four figures of the printed card, as the text and the reader do it
CARD = {k: round(x, 4) for k, x in HEH.items()}
FIRST = (1.72694, 0.25961, 0.03903)            # the density after round 1 of the lab, where each line is rounded to five decimals
SECOND = solve(CARD, FIRST)                    # level, c1, c2 and density at the end of round 2
assert max(abs(x - y) for x, y in zip(FIRST, solve(CARD, (0, 0, 0))[3], strict=True)) < 3e-4
assert [round(x, 4) for x in fock(CARD, FIRST)] == [-1.3903, -0.9731, -0.7428] and [round(x, 4) for x in SECOND[3]] == [1.3342, 0.5166, 0.2000]


# ------------------------------------------------------------------------------- the functions and the clouds
def phi(which, x, away=0.0):
    """Function 1 at the origin or function 2 at R, at the place x on the axis and at the distance `away` from it."""
    zeta, place = ((2.0925, 0.0), (1.24, R))[which - 1]
    r2 = (np.asarray(x, float) - place) ** 2 + np.asarray(away, float) ** 2
    return sum(w * (2 * g * zeta**2 / math.pi) ** 0.75 * np.exp(-g * zeta**2 * r2) for g, w in hf.BELLS)


def density(x, p=END, away=0.0):
    a, b = phi(1, x, away), phi(2, x, away)
    return p[0] * a * a + 2 * p[1] * a * b + p[2] * b * b


def dots(n, seed=13, p=END):
    """n places drawn by chance from the cloud of HeH+, seen from the side: along the axis and across it. The density is a sum of round
    bells with positive weights, so choose a bell by its share and then a place in it."""
    f = [(0.0, [(g * 2.0925**2, c) for g, c in hf.BELLS]), (R, [(g * 1.24**2, c) for g, c in hf.BELLS])]
    bells = [(q, w * k * (math.pi / q) ** 1.5, x) for w, i, j in ((p[0], 0, 0), (2 * p[1], 0, 1), (p[2], 1, 1)) for q, k, x in hf.product(f[i], f[j])]
    share = np.array([b[1] for b in bells])
    assert abs(share.sum() - 2) < 1e-4
    rng = np.random.default_rng(seed)
    pick = rng.choice(len(bells), n, p=share / share.sum())
    q, x = np.array([b[0] for b in bells])[pick], np.array([b[2] for b in bells])[pick]
    wide = 1 / np.sqrt(2 * q)
    return np.c_[x + wide * rng.standard_normal(n), wide * rng.standard_normal(n)]


def rings(f, level, lo=-3.0, hi=5.0, n=161):
    """The outlines of the places where f(x, away) is over `level`, seen from the side. f must fall when `away` grows."""
    out, up = [], []
    for x in np.linspace(lo, hi, n):
        if f(x, 0.0) <= level:
            out, up = [*out, up] if len(up) > 2 else out, []
            continue
        a, b = 0.0, 6.0
        for _ in range(40):
            m = (a + b) / 2
            a, b = (m, b) if f(x, m) > level else (a, m)
        up.append((x, a))
    out = [*out, up] if len(up) > 2 else out
    return [[*u, *((x, -y) for x, y in reversed(u))] for u in out]


# ------------------------------------------------------------------------------- drawings
def lines(c, x, y, *words, step=0.42, pos="center", gap=0, **kw):
    """Some lines of words under each other. The first one is at the height y."""
    for i, w in enumerate(words):
        c.text((x, y - i * step), STRUT + w, pos=pos, gap=gap, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", r=0.12, width=0.7, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, dash=dash, layer=BACK)


def box(c, x0, y0, x1, y1, *words, color=TOTAL, k=0.88, step=0.45, **kw):
    """A tinted box with its words in the middle."""
    card(c, x0, y0, x1, y1, color=color, fill=tint(color, k), width=1.0)
    lines(c, (x0 + x1) / 2, (y0 + y1) / 2 + step * (len(words) - 1) / 2, *words, step=step, **kw)


def bar(c, x0, y0, x1, y1, color, k=0.55, width=0.8, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=tint(color, k), width=width, dash=dash)


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def num(v, digits=4):
    """A number for a label, with a minus sign."""
    s = f"{abs(v):.{digits}f}"
    return ("{-}" if v < 0 and float(s) else "") + s


def electron(c, x, y, up=True, h=0.36, color=TOTAL):
    a, b = (y - h / 2, y + h / 2) if up else (y + h / 2, y - h / 2)
    c.path([(x, a), (x, b)], color=color, width=1.1, arrow="->", layer=MARK)


def square(c, x, y, a, title=None, w=1.3, h=0.62, digits=4, color=TOTAL, most=3.0, colors=None, small=True):
    """A table of numbers with its upper left corner at (x, y). The larger the number, the darker the cell."""
    n, m = len(a), len(a[0])
    for i in range(n):
        for j in range(m):
            px, py = x + j * w, y - (i + 1) * h
            colour = colors[i][j] if colors else color
            k = 0.8 if colors else 1 - 0.55 * min(1, abs(a[i][j]) / most) ** 0.7
            c.polygon([(px, py), (px + w, py), (px + w, py + h), (px, py + h)], color=None, fill=tint(colour, k), layer=BACK)
            c.label((px + w / 2, py + h / 2), num(a[i][j], digits), pos="center", size="footnotesize" if small else "", tick=small)
    for i in range(1, n):
        c.segment((x, y - i * h), (x + m * w, y - i * h), color="white", width=1.0, layer=BACK)
    for j in range(1, m):
        c.segment((x + j * w, y), (x + j * w, y - n * h), color="white", width=1.0, layer=BACK)
    c.polygon([(x, y), (x + m * w, y), (x + m * w, y - n * h), (x, y - n * h)], color="ink", width=0.9)
    if title:
        c.label((x + m * w / 2, y + 0.3), title, pos="center")


def nucleus(c, p, name, r=0.2, charge=True):
    c.circle(p, r, color=None, fill=TOTAL, layer=MARK)
    c.text(p, name, color="white", size="footnotesize", tick=True)


__all__ = [
    "BACK", "BOTH", "CARD", "DATA", "END", "EV", "FILL", "FIRST", "FULL", "GAIN", "GREY", "H2", "HEH", "KINETIC", "MAIN", "MARK", "MINUS", "ONE", "PATH", "PLUS", "POTENTIAL", "R",
    "SECOND", "SIX", "SQUARE", "START", "STRUT", "TOTAL", "TWO", "at_first", "bar", "box", "card", "dens", "density", "dots", "electron", "energy", "fock", "frame", "hf",
    "lines", "math", "np", "nucleus", "num", "page", "phi", "pl", "rings", "rows", "solve", "square", "tint", "walk",
]  # fmt: skip
