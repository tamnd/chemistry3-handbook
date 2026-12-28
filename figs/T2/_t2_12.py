"""Shared by the figures of T2, Chapter 12: the least work, the flow through a dense skin with and without the pile, the loading
curves of the data set T2/loading-curves, a front with a fixed shape, and small drawings of water, salt, gases, beds and pistons.

Each number of the text is compared here or in the figure by an `assert`.
"""

import csv
import math
import random
from pathlib import Path

from _t2 import BACK, FILL, GREY, HEAT, MAIN, MARK, MOLECULES, STILL, WATER, hatch, tint, words

ROOT = Path(__file__).resolve().parents[2]
RT = 8.314462 * 298.15 / 1000                                       # kJ/mol
SEA, SALT_SEA = 26.0, 35.0                                          # bar and g/L
A_SKIN, B_SKIN, K_FILM = 1.0, 0.050, 86.4                           # L/(m^2 h bar), L/(m^2 h), L/(m^2 h)
FILM_UM = 1.5e-9 / 2.4e-5 * 1e6                                     # micrometres
FIRST = SEA * 1e5 / 3.6e6                                           # kWh/m^3, the first drop
BOIL = 40.65 * 997.05 / 18.01528 / 3.6                              # kWh/m^3
SALT = "#9D174D"
CARBON = "#374151"
assert abs(K_FILM - 2.4e-5 * 3.6e6) < 1e-6 and 62 < FILM_UM < 63 and round(FIRST, 2) == 0.72 and round(BOIL) in (625, 627)


# ---------------------------------------------------------------------------------------------- the least work
def mix(x):
    """The sum of x ln(1/x) for a pair."""
    return 0.0 if x in (0, 1) else -x * math.log(x) - (1 - x) * math.log(1 - x)


def first(x):
    """The least work for the first mole, in kJ."""
    return RT * math.log(1 / x)


assert round(RT * mix(0.5), 2) == 1.72 and round(RT * (mix(0.5) - mix(0.05)), 2) == 1.23
assert round(first(0.000425), 1) == 19.2 and round(first(0.12), 1) == 5.3


# ---------------------------------------------------------------------------------------------- the skin
def flow(p, pi=SEA, a=A_SKIN, k=None):
    """The water in L/(m^2 h) at the pressure p in bar. With k the salt at the wall piles up."""
    if k is None or p <= pi:
        return a * (p - pi)
    lo, hi = 0.0, a * (p - pi)
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if a * (p - pi * math.exp(m / k)) > m else (lo, m)
    return lo


assert [flow(p) for p in (30, 40, 55, 60)] == [4, 14, 29, 34]
assert [round(flow(p, k=K_FILM)) for p in (40, 60, 80, 100, 120)] == [11, 25, 39, 52, 65]


# ---------------------------------------------------------------------------------------------- the loading curves
SITES = {}
with open(ROOT / "data/T2/loading-curves/extract/curves.csv") as f:
    for r in csv.DictReader(f):
        SITES.setdefault((r["solid"], r["gas"]), []).append((float(r["q_mol_per_kg"]), float(r["b0_m3_per_mol"]), float(r["dU_J_per_mol"])))


def held(solid, gas, bar, celsius=21.0):
    """mol for each kg of solid, at the pressure of this gas alone."""
    t = celsius + 273.15
    c = bar * 1e5 / (8.314462 * t)
    out = 0.0
    for q, b0, du in SITES[solid, gas]:
        b = b0 * math.exp(-du / (8.314462 * t))
        out += q * b * c / (1 + b * c)
    return out


ZEO, COAL = "zeolite 13X", "activated carbon"
assert [round(held(ZEO, "CO2", p), 2) for p in (0.1, 1, 5)] == [2.71, 4.23, 5.05]
assert [round(held(ZEO, "CO2", p, 100), 2) for p in (0.1, 1, 5)] == [0.41, 1.90, 3.06]
assert [round(held(COAL, "CO2", p), 2) for p in (0.1, 1, 5)] == [0.59, 2.24, 5.07]


# ---------------------------------------------------------------------------------------------- a front
def front(x, mid, width):
    """The share at the place x: 1 behind the front and 0 before it. The front has the length `width` and ends there."""
    if width <= 0:
        return 1.0 if x < mid else 0.0
    s = (x - mid) / width
    return 1.0 if s <= -0.5 else 0.0 if s >= 0.5 else 0.5 * (1 - math.sin(math.pi * s))


def rise(t, mid, half):
    """The exit against the time: 5 percent at mid - half and 95 percent at mid + half."""
    return 1 / (1 + math.exp(-(t - mid) * math.log(19) / half))


# ---------------------------------------------------------------------------------------------- small drawings
def scatter(seed, x0, y0, x1, y1, n, d):
    """n places in a box, no two closer than d."""
    rng = random.Random(seed)
    out = []
    for _ in range(20000):
        if len(out) == n:
            return out
        p = (rng.uniform(x0, x1), rng.uniform(y0, y1))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) >= d for q in out):
            out.append(p)
    raise ValueError(f"no room for {n} places")


def drop(c, x, y, r=0.085, colour=WATER, layer=MARK):
    """A molecule of water."""
    c.circle((x, y), r, fill=colour, color=colour, width=0.3, layer=layer)


def ion(c, x, y, r=0.12, layer=MARK):
    """An ion of salt."""
    c.circle((x, y), r, fill=SALT, color=SALT, width=0.3, layer=layer)


def carbon(c, x, y, a=0.0, r=0.075, layer=MARK):
    """A molecule of carbon dioxide: three circles in a row."""
    for s, ink in ((-1.6, HEAT), (1.6, HEAT), (0, CARBON)):
        c.circle((x + s * r * math.cos(a), y + s * r * math.sin(a)), r, fill=ink, color=ink, width=0.3, layer=layer)


def nitrogen(c, x, y, a=0.0, r=0.085, layer=MARK):
    """A molecule of nitrogen: two pale circles."""
    for s in (-0.8, 0.8):
        c.circle((x + s * r * math.cos(a), y + s * r * math.sin(a)), r, fill=tint(WATER, 0.45), color=WATER, width=0.4, layer=layer)


def fluid(c, x0, y0, x1, y1, k=0.82, colour=WATER, edge=None):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(colour, k), color=edge, width=0.8 if edge else 0.0, layer=BACK)


def cell(c, x, y, w, h, bar, seed, way):
    """Sea water on the left and fresh water on the right of a skin, with a piston on the sea. (x, y) is the lower left corner,
    way is -1 for water into the sea, 0 for rest and 1 for fresh water out."""
    m = x + 0.55 * w
    fluid(c, x + 0.35, y, m, y + h, 0.78)
    fluid(c, m, y, x + w, y + h, 0.9)
    c.path([(x, y + h), (x + w, y + h), (x + w, y), (x, y)], color="ink", width=1.0)
    c.polygon([(x + 0.2, y + 0.03), (x + 0.4, y + 0.03), (x + 0.4, y + h - 0.03), (x + 0.2, y + h - 0.03)], fill=GREY, color=GREY, width=0.5, layer=FILL)
    hatch(c, m - 0.09, y, m + 0.09, y + h, step=0.16)
    for p in scatter(seed, x + 0.65, y + 0.2, m - 0.3, y + h - 0.2, 9, 0.38):
        ion(c, *p, r=0.09)
    if bar:
        c.arrow((x - 0.85, y + h / 2), (x + 0.16, y + h / 2), color="ink", width=0.8 + bar / 25)
    if way:
        a, b = (m + 0.75, m - 0.75) if way < 0 else (m - 0.75, m + 0.75)
        for q in (0.28, 0.72):
            c.arrow((a, y + q * h), (b, y + q * h), color=WATER, width=1.9, layer=MARK)
    return m


def ring(c, x, y, rx, ry, a0=0, a1=360, n=72, **kw):
    """A part of an ellipse as a line."""
    c.path([(x + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), y + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)], **kw)


def spiral(c, x, y, r0, r1, turns, start=0.0, flat=1.0, n=60, **kw):
    """A sheet that is rolled up, seen from the end. flat < 1 is the view from the side."""
    pts = []
    for i in range(int(n * turns) + 1):
        a = start + 2 * math.pi * i / n
        r = r0 + (r1 - r0) * i / (n * turns)
        pts.append((x + flat * r * math.cos(a), y + r * math.sin(a)))
    c.path(pts, **kw)


def valve(c, x, y, is_open, up=True, r=0.17):
    """Two triangles, tip to tip: green when gas goes through, grey with a bar when it is shut."""
    ink = MOLECULES if is_open else GREY
    for s in (-1, 1):
        pts = [(x, y), (x - 0.8 * r, y + s * r), (x + 0.8 * r, y + s * r)] if up else [(x, y), (x + s * r, y - 0.8 * r), (x + s * r, y + 0.8 * r)]
        c.polygon(pts, fill=tint(ink, 0.2 if is_open else 0.75), color=ink, width=0.8, layer=MARK)


def bed(c, x0, y0, x1, y1, share=lambda s: 0.0, seed=3, r=0.1, up=True):
    """A bed of grains. share(s) says how full the grains are at the part s of the way, from the lower end (up) or the left end."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="white", color="ink", width=1.0, layer=BACK)
    i = 0
    y = y0 + r + 0.03
    while y < y1 - r:
        x = x0 + r + 0.03 + (r if i % 2 else 0)
        while x < x1 - r:
            s = (y - y0) / (y1 - y0) if up else (x - x0) / (x1 - x0)
            c.circle((x, y), 0.88 * r, n=24, fill=tint(MOLECULES, 0.93 - 0.75 * share(s)), color=tint(MOLECULES, 0.3), width=0.4, layer=FILL)
            x += 2 * r + 0.02
        y += 1.8 * r
        i += 1


def label_line(c, p, q, lines, pos="right", colour="ink"):
    """A thin line from the thing at p to its name at q."""
    c.segment(p, q, color=GREY, width=0.5, layer=MAIN)
    words(c, *q, lines, pos=pos, colour=colour)


__all__ = ["A_SKIN", "BOIL", "B_SKIN", "CARBON", "COAL", "FILM_UM", "FIRST", "K_FILM", "RT", "SALT", "SALT_SEA", "SEA", "ZEO", "bed", "carbon", "cell",
           "drop", "first", "flow", "fluid", "front", "held", "ion", "label_line", "mix", "nitrogen", "ring", "rise", "scatter", "spiral", "valve"]
