"""Shared by the figures of T1, Chapter 7: the numbers of the chapter, the small chains of propane and butane, a tank with two
layers, a gas cartridge and a lens. All in centimetres."""

import csv
import math
import random
from pathlib import Path

from _t1 import BACK, FILL, GREY, MAIN, MARK, MASS, WATER, tint, words
from _t1_08 import plot, rect
from _t1_numbers import BUTANE, CAMPING_T, PROPANE

PROP, BUT, ISO = "#C81E3A", "#55606E", "#0F766E"            # propane, butane and isobutane, on every page of the chapter
LIQ, VAP = "#1D4ED8", "#8A5A00"                             # the line of the liquid (first bubble) and of the vapour (last drop)
METAL = "#9AA3AF"
SEA, PASS = 1.013, 0.70                                     # bar: the air at the sea and at 3000 m

# ------------------------------------------------------------------------------------------ numbers
# bar, every 5 degrees Celsius from -45 to 40, from the NIST WebBook
TT = tuple(range(-45, 45, 5))
P_PROPANE = (0.8905, 1.1112, 1.3723, 1.6783, 2.0343, 2.4452, 2.9162, 3.4528, 4.0604, 4.7446, 5.5112, 6.366, 7.3151, 8.3646, 9.5207, 10.79, 12.179, 13.694)
P_BUTANE = (0.127, 0.16791, 0.21902, 0.2821, 0.35909, 0.45213, 0.56346, 0.69552, 0.85089, 1.0323, 1.2425, 1.4845, 1.7615, 2.0765, 2.4329, 2.8341, 3.2836, 3.7848)
P_ISO = (0.22107, 0.28702, 0.36797, 0.46622, 0.58427, 0.72477, 0.89053, 1.0845, 1.3098, 1.5696, 1.8672, 2.2061, 2.5899, 3.0222, 3.5067, 4.0472, 4.6477, 5.3121)
A, B = dict(zip(CAMPING_T, PROPANE)), dict(zip(CAMPING_T, BUTANE))
for _t in CAMPING_T:
    assert abs(P_PROPANE[TT.index(_t)] / A[_t] - 1) < 0.004 and abs(P_BUTANE[TT.index(_t)] / B[_t] - 1) < 0.004


def pure(table, t):
    """The vapour pressure at t degrees Celsius: the logarithm is a straight line in 1/T between two rows."""
    for a, b, p, q in zip(TT, TT[1:], table, table[1:]):
        if a <= t <= b:
            f = (1 / (t + 273.15) - 1 / (a + 273.15)) / (1 / (b + 273.15) - 1 / (a + 273.15))
            return math.exp(math.log(p) * (1 - f) + math.log(q) * f)
    raise ValueError(t)


def bubble(z, t=20):
    """The pressure of the first bubble of propane and butane, in bar, with the rounded numbers of the page."""
    return z * A[t] + (1 - z) * B[t]


def dew(z, t=20):
    return 1 / (z / A[t] + (1 - z) / B[t])


def layers(p, t=20):
    """The shares of propane in the liquid and in the vapour at the pressure p."""
    x = (p - B[t]) / (A[t] - B[t])
    return x, x * A[t] / p


def left_side(z, k, beta):
    return sum(a * (b - 1) / (1 + beta * (b - 1)) for a, b in zip(z, k))


def solve(z, k):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if left_side(z, k, m) > 0 else (lo, m)
    return (lo + hi) / 2


def big_steps(steps=6, size=1.0, liquid=10.0, propane=3.0, t=0):
    """The paper lab: rows of (liquid, propane, x, p, y)."""
    rows = []
    for _ in range(steps + 1):
        x = propane / liquid
        p = bubble(x, t)
        y = x * A[t] / p
        rows.append((liquid, propane, x, p, y))
        propane, liquid = propane - y * size, liquid - size
    return rows


def tiny_steps(x0=0.3, t=0, n=4000):
    """The share of the liquid that is left, and the pressure, for tiny steps from the full cartridge to the last 0.5 percent."""
    left, prop, out = 1.0, x0, []
    d = 1 / n
    while left > 0.005:
        x = prop / left
        p = bubble(x, t)
        out.append((left, p, x))
        prop, left = prop - d * x * A[t] / p, left - d
    return out


X, Y = layers(4.2)
BETA = (0.5 - X) / (Y - X)
assert (round(X, 3), round(Y, 3), round(BETA, 3)) == (0.338, 0.672, 0.486)
assert (round(bubble(0.5), 2), round(dew(0.5), 2)) == (5.22, 3.33)
assert [round(r[3], 2) for r in big_steps()] == [2.14, 1.99, 1.83, 1.65, 1.45, 1.26, 1.10]

_DATA = Path(__file__).resolve().parents[2] / "data" / "P3" / "zawidzki-1900" / "extract"


def measured(name):
    """The rows of a table of 1900 as (x, y or None, mmHg), shares from 0 to 1."""
    with open(_DATA / name, encoding="utf-8", newline="") as f:
        return [(float(r["x_percent"]) / 100, float(r["y_percent"]) / 100 if r["y_percent"] else None, float(r["total_mmHg"]))
                for r in csv.DictReader(ln for ln in f if not ln.startswith("#"))]


# ------------------------------------------------------------------------------------------ molecules
BEADS = {"P": [(-1, -0.3), (0, 0.3), (1, -0.3)], "B": [(-1.5, -0.3), (-0.5, 0.3), (0.5, -0.3), (1.5, 0.3)],
         "I": [(0, 0), (0, 1.05), (-0.95, -0.55), (0.95, -0.55)]}
INK = {"P": PROP, "B": BUT, "I": ISO}


def chain(c, x, y, kind, r=0.1, turn=0.0, layer=MAIN):
    """One molecule as a chain of its carbon atoms: P propane (three, red), B butane (four, grey), I isobutane (a branch)."""
    a = math.radians(turn)
    s = 1.45 * r
    pts = [(x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a))) for u, v in BEADS[kind]]
    colour = INK[kind]
    fill = tint(colour, 0.25 if kind == "P" else 0.55)
    for p in pts:
        c.circle(p, r, color=colour, width=0.8, fill=fill, layer=layer)


def rows_of(c, x0, y0, x1, y1, kinds, across, r=0.1, seed=1, jitter=0.03):
    """Molecules close together, in rows that are a little out of order. kinds is a word such as "PBBP"."""
    luck = random.Random(seed)
    kinds = list(kinds)
    luck.shuffle(kinds)
    up = math.ceil(len(kinds) / across)
    a, b = (x1 - x0) / across, (y1 - y0) / up
    for n, k in enumerate(kinds):
        i, j = divmod(n, across)
        shift = 0.12 * a * (1 if i % 2 else -1)
        chain(c, x0 + a * (j + 0.5) + shift + luck.uniform(-jitter, jitter), y0 + b * (i + 0.5) + luck.uniform(-jitter, jitter), k, r, luck.choice((8, -10, 172, 14, -16)))


def scattered(c, x0, y0, x1, y1, kinds, r=0.1, seed=1, apart=None, keep_out=None):
    """Molecules far apart in a box: a place for each one by luck, never nearer than `apart`.
    keep_out is a box (x0, y0, x1, y1) that stays empty."""
    luck = random.Random(seed)
    kinds = list(kinds)
    luck.shuffle(kinds)
    reach = {"P": 2.6 * r, "B": 3.3 * r, "I": 2.7 * r}
    apart = apart or 0.0
    done = []
    for k in kinds:
        for _ in range(8000):
            p = (luck.uniform(x0 + reach[k], x1 - reach[k]), luck.uniform(y0 + reach[k], y1 - reach[k]))
            if keep_out and keep_out[0] - reach[k] < p[0] < keep_out[2] + reach[k] and keep_out[1] - reach[k] < p[1] < keep_out[3] + reach[k]:
                continue
            if all(math.dist(p, q) > reach[k] + reach[m] + apart for q, m in done):
                break
        else:
            raise ValueError("no room for all the molecules")
        done.append((p, k))
        chain(c, *p, k, r, luck.uniform(0, 360))


# ------------------------------------------------------------------------------------------ things
def tank(c, x0, y0, x1, y1, level, r=0.35, liquid=WATER, k=0.85):
    """A tank with round corners. level is the height of the liquid as a share of the tank."""
    c.rounded_rect(x0, y0, x1, y1, r, color=None, fill="white", layer=BACK)
    if level:
        top = y0 + level * (y1 - y0)
        n = 10
        left = [(x0 + r - r * math.sin(math.pi * i / 2 / n), y0 + r - r * math.cos(math.pi * i / 2 / n)) for i in range(n + 1)]
        right = [(x1 - r + r * math.sin(math.pi * i / 2 / n), y0 + r - r * math.cos(math.pi * i / 2 / n)) for i in range(n, -1, -1)]
        c.path([*left, (x0, top), (x1, top), *right], closed=True, color=None, fill=tint(liquid, k), layer=BACK)
        c.segment((x0, top), (x1, top), color=liquid, width=1.0, layer=FILL)
    c.rounded_rect(x0, y0, x1, y1, r, color="ink", width=1.3)


def cartridge(c, x, y, s=1.0, level=None, stripe=PROP):
    """A gas cartridge that stands on its own, with the middle of its floor at (x, y). level shows the liquid in it."""
    w, h = 1.0 * s, 1.0 * s
    body = [(x - w, y), (x + w, y), (x + w, y + h)]
    n = 16
    dome = [(x + w * math.cos(math.pi * i / 2 / n), y + h + 0.55 * s * math.sin(math.pi * i / 2 / n)) for i in range(n + 1)]
    dome = [p for p in dome if p[0] > x + 0.25 * s]
    out = [*body, *dome, (x + 0.25 * s, dome[-1][1])]
    pts = [*out, *[(2 * x - a, b) for a, b in reversed(out)]]
    c.path(pts, closed=True, width=1.2, fill=tint(METAL, 0.62) if level is None else "white")
    if level is not None:
        top = y + level * 1.5 * s
        c.path([(x - w + 0.03, y + 0.03), (x + w - 0.03, y + 0.03), (x + w - 0.03, min(top, y + h)), (x - w + 0.03, min(top, y + h))], closed=True, color=None,
               fill=tint(WATER, 0.75))
        c.segment((x - w, top), (x + w, top), color=WATER, width=1.0)
    elif stripe:
        rect(c, x - w, y + 0.3 * s, x + w, y + 0.62 * s, colour=None, fill=tint(stripe, 0.35))
        c.path(pts, closed=True, width=1.2)
    top = dome[-1][1]
    rect(c, x - 0.16 * s, top, x + 0.16 * s, top + 0.2 * s, width=1.0, fill=tint(METAL, 0.3))
    return top + 0.2 * s


def lens(c, box, ylim=(1.5, 9.0), xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(2, 4, 6, 8), t=20, shade=True, xlabel="Share of propane", ylabel="Pressure, bar", tick=None, width=1.8):
    """The lens of propane and butane: the straight line of the first bubble and the curve of the last drop."""
    at = plot(c, box, (0, 1), ylim, xticks, yticks, xlabel, ylabel, tick=tick or (lambda v: f"{v:g}"), ytick=lambda v: f"{v:g}")
    low = [at(z / 60, dew(z / 60, t)) for z in range(61)]
    if shade:
        c.path([*low, at(1, A[t]), at(0, B[t])], closed=True, color=None, fill=tint(MASS, 0.86), layer=BACK)
    c.path([at(0, B[t]), at(1, A[t])], color=LIQ, width=width)
    c.path(low, color=VAP, width=width)
    return at


def ring(c, p, colour="ink", r=0.09, fill="white", width=1.3):
    c.circle(p, r, color=colour, width=width, fill=fill, layer=MARK)


__all__ = ["A", "B", "BACK", "BETA", "BUT", "FILL", "GREY", "ISO", "LIQ", "MAIN", "MARK", "MASS", "METAL", "PASS", "PROP", "P_BUTANE", "P_ISO", "P_PROPANE", "SEA", "TT", "VAP", "WATER", "X",
           "Y", "big_steps", "bubble", "cartridge", "chain", "dew", "layers", "left_side", "lens", "measured", "plot", "pure", "rect", "ring", "rows_of", "scattered", "solve", "tank", "tint",
           "tiny_steps", "words"]
