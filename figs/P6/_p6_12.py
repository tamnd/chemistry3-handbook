"""Shared by the figures of P6, Chapter 12: Perrin's fifty looks in the order of his page, the wobble of an energy, chains on a line and
in space, the six rows of pulls, and the small things that come back on the pages: a bell, a chain, a hairpin, a window with grains.

Each number is computed here from the data in data/ or with a fixed seed, and an `assert` compares it with the text.
"""

import csv
from math import comb, factorial, tanh
from pathlib import Path

from _p6 import invented
from _p6_05 import (BACK, ENERGY, FACTOR, FILL, FULL, GREY, MANY, MARK, MEASURED, SMALL, STORE, WAY, arrow, card, cos, exp, graph, hatch, log,
                    log10, measured, page, pi, places, radians, random, rect, sin, spring, sqrt, tint, words)
from _p6_numbers import K_B, R

DATA = Path(__file__).parents[2] / "data"
ROOM = 298.15


def rows(path):
    with open(DATA / path, encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def mean(v):
    return sum(v) / len(v)


def variance(v):
    m = mean(v)
    return sum((x - m) ** 2 for x in v) / len(v)


# ---------------------------------------------------------------------------------------------- counts
_page = rows("P1/perrin-1909/extract/fifty-looks.csv")
LOWER, UPPER = ([int(r[c]) for r in _page] for c in ("lower", "upper"))
assert len(LOWER) == 50 and [round(v, 2) for v in (mean(LOWER), variance(LOWER), mean(UPPER), variance(UPPER))] == [2.12, 1.63, 0.92, 1.07]


def pure(m, n):
    """The chance of the count n when things come and go freely and the mean is m."""
    return exp(-m) * m**n / factorial(n)


def draw(rnd, m):
    """A count by pure chance with the mean m."""
    n, p, u = 0, exp(-m), rnd.random()
    while u > p and n < 60:
        u -= p
        n += 1
        p *= m / n
    return n


# ---------------------------------------------------------------------------------------------- energy and chains
GRAM = 4.18e6 * 0.99705                                                                    # J/(K m3), water at 25 degrees


def cube_wobble(edge):
    """The standard deviation in kelvin of the temperature of a cube of water; the edge is in metres."""
    return ROOM * sqrt(K_B / (GRAM * edge**3))


assert [f"{cube_wobble(a):.3g}" for a in (3e-9, 1e-8, 3e-8, 1e-6)] == ["3.3", "0.543", "0.104", "0.000543"]


def space(y):
    """The mean step of a link in space, along the pull, in units of its length. y is f b / kT."""
    return y / 3 if y < 1e-4 else 1 / tanh(y) - 1 / y


def pull_for(share, law=space):
    """The pull y that stretches a chain to this share of its length."""
    lo, hi = 0.0, 700.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if law(m) < share else (lo, m)
    return lo


assert [round(space(y), 3) for y in (0.5, 1, 2, 3, 5, 10)] == [0.164, 0.313, 0.537, 0.672, 0.8, 0.9] and f"{pull_for(0.5):.2f}" == "1.80"

STATE = [0]


def chance(m=None):
    """The next number between 0 and 1, or below m as a whole number: x -> 48271 x mod (2^31 - 1), as in the moving figures."""
    STATE[0] = STATE[0] * 48271 % 2147483647
    return STATE[0] / 2147483647 if m is None else int(m * STATE[0] / 2147483647)


def start(seed):
    STATE[0] = 7919 * seed
    for _ in range(10):
        chance()


def chain_in_space(n):
    """The places of the joints of a chain of n links of the length 1, each link in any direction."""
    x = y = z = 0.0
    out = [(x, y, z)]
    for _ in range(n):
        c, a = 2 * chance() - 1, 2 * pi * chance()
        s = sqrt(1 - c * c)
        x, y, z = x + s * cos(a), y + s * sin(a), z + c
        out.append((x, y, z))
    return out


def place3(p, turn, tilt):
    """A point of space on the paper, and its depth. Turn is about the upright axis, tilt towards the reader; as in interactive/space."""
    x, y, z = p
    a, b = radians(turn), radians(tilt)
    u, w = x * cos(a) + z * sin(a), -x * sin(a) + z * cos(a)
    return u, y * cos(b) - w * sin(b), y * sin(b) + w * cos(b)


# ---------------------------------------------------------------------------------------------- work
PULLS = [r for r in rows("P6/rna-pulls-2005/extract/table-1.csv") if r["molecule"] == "hairpin"]
OPEN = [(float(r["mean_open_kT"]), float(r["spread_open_kT"])) for r in PULLS]
CLOSE = [(float(r["mean_close_kT"]), float(r["spread_close_kT"])) for r in PULLS]
BELLS = [m - s * s / 2 for m, s in OPEN] + [m + s * s / 2 for m, s in CLOSE]
assert [f"{v:.1f}" for v in BELLS] == ["108.1", "110.3", "110.6", "111.1", "110.6", "110.2"]


def upper(gap):
    """The share of the upper one of two states; the gap is in kT."""
    return 1 / (1 + exp(gap))


def lift(strokes):
    """The mean work, in kT, to lift the upper state from 1 to 2 kT in equal strokes with a rest after each."""
    return sum(upper(1 + i / strokes) for i in range(strokes)) / strokes


D_A = log((1 + exp(-1)) / (1 + exp(-2)))
assert [f"{lift(n):.4f}" for n in (1, 2, 4, 10, 100)] == ["0.2689", "0.2257", "0.2055", "0.1939", "0.1871"] and f"{D_A:.3f}" == "0.186"


def bell(x, m=0.0, s=1.0):
    return exp(-((x - m) ** 2) / (2 * s * s))


# ---------------------------------------------------------------------------------------------- drawing
def curve(c, g, f, a, b, color, name=None, at=None, dash=None, width=1.6, pos="right", size=None):
    """A computed line with its name at a point of the graph."""
    g.curve(f, a, b, color=color, width=width, **({"dash": dash} if dash else {}))
    if name:
        words(c, *g(*at), name, pos=pos, color=color, **({"size": size} if size else {}))


def under(c, g, f, a, b, color, k=0.8, n=120):
    """The area under a line, as a light tint."""
    pts = [g(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]
    c.path([g(a, 0), *pts, g(b, 0)], closed=True, color=None, fill=tint(color, k), layer=BACK)


def grain(c, x, y, r=0.1, color=WAY):
    c.circle((x, y), r, color=color, width=0.7, fill=tint(color, 0.35), layer=MARK)


def ring(c, x, y, r=0.1, color=MANY):
    """Computed for pure chance: an open ring in the colour of the ways."""
    c.circle((x, y), r, color=color, width=1.4, fill="white", layer=MARK)


def diamond(c, x, y, r=0.14, color=FACTOR):
    c.path([(x - r, y), (x, y + r), (x + r, y), (x, y - r)], closed=True, color=color, width=1.0, fill=tint(color, 0.45), layer=MARK)


def cross(c, x0, y0, x1, y1):
    """The sign of a wrong picture."""
    c.segment((x0, y0), (x1, y1), color=ENERGY, width=2.0, layer=MARK)
    c.segment((x0, y1), (x1, y0), color=ENERGY, width=2.0, layer=MARK)


def counts(c, g, values, m, total, color=WAY, wide=0.7):
    """Bars for how often each count was seen, and the rings of pure chance with the same mean."""
    for n, v in enumerate(values):
        if v:
            (x0, y0), (x1, y1) = g(n - wide / 2, 0), g(n + wide / 2, v)
            rect(c, x0, y0, x1, y1, color=color, fill=color, k=0.6, layer=FILL)
        ring(c, *g(n, total * pure(m, n)))


def link(c, x, y, right, a, color=None, width=2.2):
    """A link of a chain that begins at (x, y). Right is blue, left is red; the arrow says it too. Gives back its end."""
    x1 = x + (a if right else -a)
    c.segment((x, y), (x1, y), color=color or (WAY if right else ENERGY), width=width, arrow="->")
    return x1


def pairs(c, x, y, n, opened, gap=0.24, wide=0.5, spread=1.3, turn=True):
    """A hairpin with n pairs and its mouth at the height y. The lowest pairs are opened, and their two strands go to the sides.
    Gives back the two ends."""
    left, right = [], []
    for i in range(n):
        d = wide / 2 if i >= opened else wide / 2 + (opened - i) / max(opened, 1) * spread
        h = y + gap * i if i >= opened else y + gap * opened - 0.10 * (opened - i)
        left.append((x - d, h))
        right.append((x + d, h))
        if i >= opened:
            c.segment((x - d, h), (x + d, h), color=GREY, width=1.2)
    top = y + gap * (n - 1)
    loop = [(x + 0.34 * cos(radians(a)), top + 0.30 + 0.30 * sin(radians(a))) for a in range(-45, 226, 15)] if turn else []
    c.path([*reversed(right), ][::-1] + loop + left[::-1], color=WAY, width=2.4)
    return left[0], right[0]


def pearl(c, x, y, r=0.55, name=None):
    """A glass bead in the laser light."""
    c.circle((x, y), r, color=STORE, width=1.2, fill=tint(STORE, 0.78), layer=MARK)
    if name:
        words(c, x, y, name, size=SMALL)


def ten(p):
    return {0: "1", 1: "10", 2: "100", -1: "0.1", -2: "0.01"}.get(p, f"$10^{{{p}}}$")


def logs(c, where, low, high, down, up, xname, yname, xnames=None):
    """A graph on which both axes go by powers of ten. low, high, down and up are the powers."""
    g = graph(c, where, (low, high), (down, up), list(range(low, high + 1)), list(range(down, up + 1)), xname, yname,
              xticklabels=xnames or [ten(p) for p in range(low, high + 1)], yticklabels=[ten(p) for p in range(down, up + 1)])
    return lambda x, y: g(log10(x), log10(y))


__all__ = ["BACK", "BELLS", "CLOSE", "D_A", "DATA", "ENERGY", "FACTOR", "FILL", "FULL", "GREY", "K_B", "LOWER", "MANY", "MARK", "MEASURED",
           "OPEN", "PULLS", "R", "ROOM", "SMALL", "STORE", "UPPER", "WAY", "arrow", "bell", "card", "chain_in_space", "chance", "comb",
           "cos", "counts", "cross", "cube_wobble", "curve", "diamond", "draw", "exp", "grain", "graph", "hatch", "invented", "lift",
           "link", "log", "log10", "logs", "mean", "measured", "page", "pairs", "pearl", "pi", "place3", "places", "pull_for", "pure",
           "radians", "random", "rect", "ring", "rows", "sin", "space", "spring", "sqrt", "start", "tanh", "ten", "tint", "under", "upper",
           "variance", "words"]
