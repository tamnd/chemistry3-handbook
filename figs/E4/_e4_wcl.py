"""Shared by the figures of Chapter 7 of E4: the four clocks with their half-lives, the best line of the fourteen meteorites, a zircon,
and a stone that breaks along its grains.

Each clock has one colour: uranium with lead is violet, rubidium with strontium is blue, potassium with argon is green, carbon-14 is brown.
A measured point is a full dot, an invented one is an open ring, and the caption says so.
"""

import csv
import math
import os

from _e4_rbd import FILL, HERE, INK, LABEL, MARK, blob, np, tint

LEAD, STRONTIUM, ARGON, CARBON = "#6D28D9", "#1D4ED8", "#15803D", "#92400E"
SAND, QUARTZ = "#C9A66B", "#E8D5AE"
HALF = {"Rb": 4.97e10, "U238": 4.468e9, "U235": 7.04e8, "K": 1.248e9, "C": 5700}     # years, from data/E4/uranium-and-rubidium
RATE = {k: math.log(2) / v for k, v in HALF.items()}


def ga(slope, clock="Rb"):
    """The age in Ga of a slope, or of a ratio of daughter to mother."""
    return math.log(1 + slope) / RATE[clock] / 1e9


def grown(age, clock="Rb"):
    """The ratio of daughter to mother after so many Ga."""
    return math.exp(RATE[clock] * age * 1e9) - 1


def table(folder, name):
    with open(os.path.join(HERE, "..", "..", "data", "E4", folder, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def stones():
    """[(name, x, y, open)] of the fourteen samples of Murthy and Compston 1964."""
    return [(r["sample"], float(r["rb87_sr86"]), float(r["sr87_sr86"]), "yes" in (r["rb_brackets"], r["sr_brackets"]))
            for r in table("meteorites-rb-sr", "samples.csv")]


def best(xs, ys):
    """Slope, start, their standard uncertainties, the scatter and the mean of x of the best line."""
    x, y = np.array(xs, float), np.array(ys, float)
    n, m = len(x), x.mean()
    sxx = ((x - m) ** 2).sum()
    s = ((x - m) * (y - y.mean())).sum() / sxx
    b = y.mean() - s * m
    u = math.sqrt(((y - b - s * x) ** 2).sum() / (n - 2))
    return s, b, u / math.sqrt(sxx), u * math.sqrt(1 / n + m * m / sxx), u, m


def zircon(c, x, y, s=1.0, turn=0.0, color=LEAD, k=0.75, width=1.2, layer=FILL):
    """A grain of zircon: a short prism with a pyramid at each end. s is half of its length."""
    pts = [(-1, 0), (-0.55, 0.42), (0.55, 0.42), (1, 0), (0.55, -0.42), (-0.55, -0.42)]
    co, si = math.cos(turn), math.sin(turn)
    out = [(x + s * (co * a - si * b), y + s * (si * a + co * b)) for a, b in pts]
    c.polygon(out, fill=tint(color, k), color=color, width=width, layer=layer)
    return out


def grains(c, x0, y0, x1, y1, r=0.42, seed=3, skip=()):
    """Sand in a box: round grains in rows, none over a place (x, y, distance) in skip."""
    rng = np.random.default_rng(seed)
    y, row = y0 + r, 0
    while y < y1 - 0.6 * r:
        x = x0 + r + (r if row % 2 else 0)
        while x < x1 - 0.6 * r:
            if all(math.hypot(x - a, y - b) > d for a, b, d in skip):
                c.polygon(blob(x, y, r * rng.uniform(0.86, 1.0), int(rng.integers(1, 9999)), n=9, rough=0.1), fill=tint(SAND, rng.uniform(0.45, 0.8)),
                          color=SAND, width=0.7, layer=FILL)
            x += 2 * r
        y += 1.75 * r
        row += 1


def glass(c, x, y, s, top, below, old=0.0, neck=0.1, run=True, layer=FILL):
    """An hourglass, 2s wide and 4s high, with its middle at (x, y). top and below are the heights of the sand as parts of a half. old is
    the part of the height below that lay there at the start; it is darker. neck is half the width of the neck."""
    n = neck * s

    def side(h):                                              # half of the width at the height h from the neck, 0 to 1
        return n + (0.8 * s - n) * min(1.0, h / 0.55) ** 0.8

    hs = np.linspace(0, 1, 21)
    if top:
        q = [h for h in hs if h <= top] + [top]
        c.polygon([(x + side(h), y + 1.8 * s * h) for h in q] + [(x - side(h), y + 1.8 * s * h) for h in reversed(q)], fill=tint(SAND, 0.3), color=None, layer=layer)
    for a, b, k in ((old, below, 0.3), (0.0, old, 0.0)):
        if b > a:
            q = [a] + [h for h in hs if a < h < b] + [b]
            c.polygon([(x + side(1 - h), y - 1.8 * s * (1 - h)) for h in q] + [(x - side(1 - h), y - 1.8 * s * (1 - h)) for h in reversed(q)],
                      fill=tint(SAND, k), color=None, layer=layer)
    if run:
        c.segment((x, y + 0.1 * s), (x, y - 1.8 * s * (1 - below)), color=SAND, width=1.0, layer=layer)
    for sign in (1, -1):
        c.path([(x + sign * side(abs(h)), y + 1.8 * s * h) for h in np.linspace(-1, 1, 61)], color=INK, width=1.3, layer=MARK)
        c.segment((x - s, y + sign * 1.85 * s), (x + s, y + sign * 1.85 * s), color=INK, width=2.4, layer=LABEL)


def spot(c, p, color=STRONTIUM, r=0.085):
    """A measured point."""
    c.circle(p, r, color=color, fill=color, width=0.8, layer=MARK)
