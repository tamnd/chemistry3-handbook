"""Shared by the figures of T2, Chapter 8: the square with its curve, stairs between two lines, pots, shirts and tubs whose colour
is a share, and the numbers of the chains, of the way back and of the three ways to wash.

Each number is computed here from the constants of _t2_numbers.py, and an `assert` compares it with the text.
"""

import csv
import math
from pathlib import Path

from _t2 import GREY, HEAT, MOLECULES, STILL, SUGAR, WATER, page, words
from _t2_01 import graph, rect
from _t2_numbers import ALPHA, X_D, boiling_pressure, liquid, vapour

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, tint

ROOT = Path(__file__).resolve().parents[2]
TICKS = [0, 0.2, 0.4, 0.6, 0.8, 1]
LIGHT, HEAVY = MOLECULES, STILL                                     # the more volatile substance A, and B


# ---------------------------------------------------------------------------------------------- colours that count
def _rgb(s):
    return [int(s[i:i + 2], 16) for i in (1, 3, 5)]


def blend(a, b, t):
    """The colour between a and b, with t from 0 to 1."""
    return "#" + "".join(f"{round(p + (q - p) * t):02X}" for p, q in zip(_rgb(a), _rgb(b), strict=True))


def shade(x):
    """The colour of a mixture with the share x of A: ochre for pure B, green for pure A."""
    return blend("#E3C48A", "#5DB37C", min(max(x, 0), 1))


def soapy(share):
    """The colour of water with this share of the first soap. The scale goes with the root, so that small shares show."""
    return blend("#EAF4FC", "#C2478A", math.sqrt(min(max(share, 0), 1)))


# ---------------------------------------------------------------------------------------------- the square
def square(c, x, y, side, alpha=ALPHA, names=True, ticks=TICKS, colour=MOLECULES, width=1.8):
    """The vapour-liquid diagram with its lower left corner at (x, y): both axes from 0 to 1 with the same length."""
    g = graph(c, (x, y, x + side, y + side), (0, 1), (0, 1), ticks, ticks, "$x$, share of A in the liquid" if names else "",
              "$y$, share of A in the vapour" if names else "")
    c.path([g(0, 0), g(1, 1)], color=GREY, width=0.9)
    if alpha:
        curve(c, g, alpha, colour=colour, width=width)
    return g


def curve(c, g, alpha=ALPHA, colour=MOLECULES, width=1.8, dash="solid"):
    c.path([g(i / 100, vapour(i / 100, alpha)) for i in range(101)], color=colour, width=width, dash=dash)


def dot(c, p, colour="ink", r=0.085, ring=False):
    c.circle(p, r, fill="#FFFFFF" if ring else colour, color=colour, width=1.2 if ring else 0.5, layer=MARK)


def line(reflux, xd=X_D):
    """The operating line above the feed."""
    return lambda x: (reflux * x + xd) / (reflux + 1)


def down(reflux, n, xd=X_D, alpha=ALPHA):
    """The first n floors from the top: pairs of the liquid and the vapour that leave a floor."""
    out, y = [], xd
    for _ in range(n):
        x = liquid(y, alpha)
        out.append((x, y))
        y = line(reflux, xd)(x)
    return out


assert [round(x, 3) for x, _ in down(2, 3)] == [0.884, 0.794, 0.687] and [round(y, 3) for _, y in down(2, 4)] == [0.950, 0.906, 0.846, 0.775]
assert [round(x, 3) for x, _ in down(4, 3)] == [0.884, 0.777, 0.633] and [round(x, 3) for x, _ in down(1e9, 3)] == [0.884, 0.752, 0.549]


def stairs(c, g, floors, low, colour="ink", width=1.3):
    """The steps of `down`: across to the curve, then down to the line `low`."""
    pts = [g(floors[0][1], floors[0][1])]
    for x, y in floors:
        pts += [g(x, y), g(x, low(x))]
    c.path(pts, color=colour, width=width)


# ---------------------------------------------------------------------------------------------- the chain of pots
def split(z, part=0.5, alpha=ALPHA):
    """One stage: the feed z, of which the share `part` becomes vapour. Gives the liquid and the vapour."""
    a, b = 0.0, 1.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (a, m) if (1 - part) * m + part * vapour(m, alpha) > z else (m, b)
    return a, vapour(a, alpha)


def chain(n, z=0.5):
    """n pots, and in each a half becomes vapour: (leftover, vapour, moles of vapour from 100)."""
    out, amount = [], 100.0
    for _ in range(n):
        x, y = split(z)
        amount /= 2
        out.append((x, y, amount))
        z = y
    return out


CHAIN = chain(6)
assert [round(y, 3) for _, y, _ in CHAIN] == [0.613, 0.719, 0.809, 0.877, 0.924, 0.955]
assert [round(x, 3) for x, _, _ in CHAIN] == [0.387, 0.506, 0.629, 0.741, 0.830, 0.894]
TRACE = [0.5]
for _ in range(7):
    TRACE.append(vapour(TRACE[-1]))
assert [round(v, 3) for v in TRACE[1:]] == [0.714, 0.862, 0.940, 0.975, 0.990, 0.996, 0.998]


def with_way_back(n, reflux=2.0, pot=0.5):
    """The product of n stages over each other when the lowest is a large pot whose liquid keeps the share `pot`."""
    a, b = pot, 1.0
    for _ in range(80):
        xd = (a + b) / 2
        a, b = (a, xd) if down(reflux, n, xd)[-1][0] > pot else (xd, b)
    return a


# ---------------------------------------------------------------------------------------------- benzene and toluene
def boils(x, bar=1.01325):
    """The boiling point in °C of the mixture with the share x of benzene, from Raoult's law, and the share in the vapour."""
    a, b = 330.0, 400.0
    for _ in range(60):
        t = (a + b) / 2
        a, b = (a, t) if x * boiling_pressure(t, "benzene") + (1 - x) * boiling_pressure(t, "toluene") > bar else (t, b)
    return a - 273.15, x * boiling_pressure(a, "benzene") / bar


assert [round(boils(x)[0], 1) for x in (0, 0.5, 1)] == [110.6, 92.1, 80.1] and round(boils(0.5)[1], 3) == 0.714


def table(number):
    """The rows of a table of Zawidzki: the shares of the first substance in the liquid and in the vapour."""
    rows = csv.DictReader((ROOT / f"data/P3/zawidzki-1900/extract/table-{number}.csv").open(encoding="utf-8"))
    return [(float(r["x_percent"]) / 100, float(r["y_percent"]) / 100) for r in rows if r["y_percent"] and 0 < float(r["x_percent"]) < 100]


def ratio(x, y):
    return y / (1 - y) * (1 - x) / x


# ---------------------------------------------------------------------------------------------- washing
def in_parts(n, r=3):
    return (1 + r / n) ** -n


def against(n, r=3):
    return 1 / sum(r ** k for k in range(n + 1))


def tubs(n, r=3):
    """The soap in one volume behind each tub, from the dirty end."""
    return [against(n, r) * sum(r ** k for k in range(n - i)) for i in range(n)]


assert [round(100 * in_parts(n), 1) for n in (1, 2, 3, 4, 5)] == [25.0, 16.0, 12.5, 10.7, 9.5]
assert [round(100 * against(n), 1) for n in (1, 2, 3)] == [25.0, 7.7, 2.5] and [round(100 * t, 1) for t in tubs(3)] == [32.5, 10.0, 2.5]


# ---------------------------------------------------------------------------------------------- things
def shirt(c, x, y, w, share):
    """A shirt with its middle at (x, y). The colour is the soap in it."""
    s = w / 2
    pts = [(-0.35, 1), (-1, 0.62), (-0.78, 0.2), (-0.55, 0.36), (-0.55, -1), (0.55, -1), (0.55, 0.36), (0.78, 0.2), (1, 0.62), (0.35, 1), (0, 0.78)]
    c.polygon([(x + s * a, y + s * b) for a, b in pts], fill=soapy(share), color="ink", width=1.0, layer=FILL)


def tub(c, x, y, w, h, share, full=0.72):
    """An open tub with its lower left corner at (x, y), and water in it."""
    k = 0.1 * w
    at = lambda t: (x + k * (1 - t), x + w - k * (1 - t))                                       # noqa: E731
    a, b = at(full)
    c.polygon([(x + k, y), (x + w - k, y), (b, y + full * h), (a, y + full * h)], fill=soapy(share), color=None, width=0.0, layer=BACK)
    c.segment((a, y + full * h), (b, y + full * h), color=WATER, width=0.8)
    c.path([(x, y + h), (x + k, y), (x + w - k, y), (x + w, y + h)], color="ink", width=1.4)


def pot(c, x, y, w, h, share, up=None, level=0.45, fire=True):
    """A closed pot: a liquid of the share `share` and its vapour above it."""
    up = vapour(share) if up is None else up
    m = y + level * h
    c.polygon([(x, y), (x + w, y), (x + w, m), (x, m)], fill=shade(share), color=None, width=0.0, layer=BACK)
    c.polygon([(x, m), (x + w, m), (x + w, y + h), (x, y + h)], fill=tint(shade(up), 0.6), color=None, width=0.0, layer=BACK)
    c.segment((x, m), (x + w, m), color=GREY, width=0.8)
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=None, color="ink", width=1.3, layer=MAIN)
    if fire:
        for i in range(3):
            c.path([(x + w * (0.3 + 0.2 * i) + 0.05 * math.sin(k), y - 0.45 + 0.05 * k) for k in range(8)], color=HEAT, width=1.1)


def funnel(c, x, y, w, h, upper, lower, drops=False):
    """A funnel for two liquids: a pear with a tap; (x, y) is the middle of its lower end."""
    side = lambda t: w / 2 * (0.12 + 0.88 * math.sin(math.pi * min(t / 1.25, 1)) ** 0.8)       # noqa: E731
    ts = [i / 30 for i in range(31)]
    left = [(x - side(t), y + 0.12 * h + 0.88 * h * t) for t in ts]
    right = [(x + side(t), y + 0.12 * h + 0.88 * h * t) for t in ts]
    if drops:
        c.path([*left[:25], *reversed(right[:25])], closed=True, color=None, fill=lower, layer=BACK)
    else:
        c.path([*left[:14], *reversed(right[:14])], closed=True, color=None, fill=lower, layer=BACK)
        c.path([*left[13:25], *reversed(right[13:25])], closed=True, color=None, fill=upper, layer=BACK)
        c.segment(left[13], right[13], color=GREY, width=0.8)
    c.path(left, color="ink", width=1.3)
    c.path(right, color="ink", width=1.3)
    c.segment((x - 0.06 * w, y), (x - 0.06 * w, y + 0.12 * h), color="ink", width=1.3)
    c.segment((x + 0.06 * w, y), (x + 0.06 * w, y + 0.12 * h), color="ink", width=1.3)
    c.segment((x - 0.16 * w, y + 0.06 * h), (x + 0.16 * w, y + 0.06 * h), color="ink", width=2.0)


__all__ = ["ALPHA", "BACK", "CHAIN", "FILL", "FULL", "HEAVY", "LIGHT", "MAIN", "MARK", "TICKS", "TRACE", "X_D", "against", "blend", "boiling_pressure",
           "boils", "chain", "curve", "dot", "down", "funnel", "graph", "in_parts", "line", "liquid", "math", "page", "pot", "ratio", "rect",
           "shade", "shirt", "soapy", "split", "square", "stairs", "SUGAR", "table", "tint", "tub", "tubs", "vapour", "with_way_back", "words"]
