"""Shared by the figures of T2, Chapter 6: a pressure gauge, a pipe with water, a tap, a valve, a tank, a pump and a bed of grains, and
the formulas for the friction factor, the bed and the floating bed.

Each number is computed here from the constants below, and an `assert` compares it with the text. The measured points are read from
data/T2/pipe-friction.
"""

import csv
import math
import random
from pathlib import Path

from _t2 import GREY, STILL, cross, flux, hatch, hook, page, says, words
from _t2_02 import dot, graph, person, rect, ten

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, tint

ROOT = Path(__file__).resolve().parents[2]
G, RHO, ETA = 9.81, 998.2, 1.0016e-3                                   # water of 20 °C
BLUE, ROSE, GREEN, AMBER, SAND, HEAT = "#1F6FB8", "#9D174D", "#4D7C0F", "#B45309", "#8F5B00", "#B91C1C"
WET = tint(BLUE, 0.82)


# ---------------------------------------------------------------------------------------------- the formulas
def factor(re, rough=0.0):
    """The friction factor of Darcy: 64/Re below 2300, else the rule of Colebrook with the bumps as a share of the width."""
    if re < 2300:
        return 64 / re
    f = 0.02
    for _ in range(60):
        f = (-2 * math.log10(rough / 3.7 + 2.51 / (re * math.sqrt(f)))) ** -2
    return f


def pipe(flow, d, length, bumps=0.0):
    """(speed in m/s, Re, f, pressure in Pa) for water; the flow is in m³/s and all lengths are in m."""
    u = 4 * flow / math.pi / d**2
    re = RHO * u * d / ETA
    f = factor(re, bumps / d)
    return u, re, f, f * length / d * RHO * u * u / 2


def bed(u, d, eps=0.40, rho=RHO, eta=ETA):
    """The two parts of the equation of Ergun in Pa for each metre."""
    return 150 * eta * (1 - eps) ** 2 / eps**3 * u / d**2, 1.75 * rho * (1 - eps) / eps**3 * u * u / d


def vapour(t):
    """The vapour pressure of water in kPa between 0 and 100 °C (rule of Buck, within 0.1 % of the table in the text)."""
    return 0.61121 * math.exp((18.678 - t / 234.5) * (t / (257.14 + t)))


def density(t):
    """The density of water in kg/m³ between 0 and 100 °C, from the points of the text."""
    p = ((0, 999.8), (20, 998.2), (40, 992.2), (60, 983.2), (80, 971.8), (100, 958.4))
    a = min(int(t // 20), 4)
    (t0, r0), (t1, r1) = p[a], p[a + 1]
    return r0 + (r1 - r0) * (t - t0) / (t1 - t0)


def smooth_points():
    """(set, Re, f) of polished pipes."""
    with open(ROOT / "data/T2/pipe-friction/extract/smooth.csv", encoding="utf-8") as f:
        return [(r["set"], float(r["reynolds"]), float(r["friction_factor"])) for r in csv.DictReader(f)]


def rough_points():
    """(radius over grain, log Re, log f) of the pipes with sand."""
    with open(ROOT / "data/T2/pipe-friction/extract/rough.csv", encoding="utf-8") as f:
        return [(r["radius_over_grain"], float(r["log_reynolds"]), float(r["log_100_friction_factor"]) - 2) for r in csv.DictReader(f)]


# ---------------------------------------------------------------------------------------------- the things
def needle(share):
    a = math.radians(225 - 270 * share)
    return math.cos(a), math.sin(a)


def gauge(c, x, y, r=0.42, share=None, second=None, stem=0.0, name="", colour=ROSE):
    """A gauge with its middle at (x, y). `share` from 0 to 1 is the place of the needle, `second` is a paler needle, and `stem` is the
    length of the little pipe below it."""
    if stem:
        c.segment((x, y - r), (x, y - r - stem), color=GREY, width=1.6)
    c.circle((x, y), r, fill="white", color="ink", width=1.0, layer=FILL)
    for k in range(6):
        a = needle(k / 5)
        c.segment((x + 0.80 * r * a[0], y + 0.80 * r * a[1]), (x + 0.96 * r * a[0], y + 0.96 * r * a[1]), color=GREY, width=0.6)
    if second is not None:
        a = needle(second)
        c.segment((x, y), (x + 0.74 * r * a[0], y + 0.74 * r * a[1]), color=GREY, width=1.1, dash="dashed")
    if share is not None:
        a = needle(share)
        c.segment((x, y), (x + 0.78 * r * a[0], y + 0.78 * r * a[1]), color=colour, width=1.7)
        dot(c, x, y, 0.09 * r / 0.42, colour)
    if name:
        words(c, x, y, name)


def tube(c, x0, x1, y, h, walls=True, colour=BLUE, k=0.80):
    """A level pipe with water, h high, with its middle at the height y."""
    rect(c, x0, y - h / 2, x1, y + h / 2, colour=None, fill=colour, k=k, width=0, layer=BACK)
    if walls:
        for s in (-1, 1):
            c.segment((x0, y + s * h / 2), (x1, y + s * h / 2), color="ink", width=1.3)


def tank(c, x0, y0, x1, y1, level, colour=BLUE, k=0.82):
    """An open tank; `level` is the height of its water on the page."""
    rect(c, x0, y0, x1, level, colour=None, fill=colour, k=k, width=0, layer=BACK)
    c.segment((x0, level), (x1, level), color=colour, width=1.0)
    c.path([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], color="ink", width=1.4)


def pump(c, x, y, r=0.42, colour="ink"):
    """The sign of a pump: a circle with its outlet to the right."""
    c.circle((x, y), r, fill="white", color=colour, width=1.5, layer=FILL)
    c.polygon([(x - 0.55 * r, y + 0.72 * r), (x - 0.55 * r, y - 0.72 * r), (x + 0.86 * r, y)], fill=tint(colour, 0.6), color=colour, width=0.9)


def valve(c, x, y, r=0.32, colour="ink"):
    """The sign of a valve in a level pipe: two triangles, tip to tip."""
    c.polygon([(x - r, y - 0.62 * r), (x - r, y + 0.62 * r), (x + r, y - 0.62 * r), (x + r, y + 0.62 * r)], fill="white", color=colour, width=1.2)
    c.segment((x, y), (x, y + 0.9 * r), color=colour, width=1.1)
    c.segment((x - 0.45 * r, y + 0.9 * r), (x + 0.45 * r, y + 0.9 * r), color=colour, width=1.4)


def heap(x0, y0, x1, y1, r, seed=1, loose=1.0, spread=0.0):
    """Places of grains in rows that are a little out of order. `loose` is the distance as a share of a dense row."""
    rng, out, row, y = random.Random(seed), [], 0, y0 + r
    while y <= y1 - r + 1e-9:
        x = x0 + r + (row % 2) * r * loose
        while x <= x1 - r + 1e-9:
            j = spread * r
            out.append((min(max(x + rng.uniform(-j, j), x0 + r), x1 - r), y + rng.uniform(-j, j) * (0 if row == 0 else 1), r))
            x += 2 * r * loose
        y += 1.74 * r * loose
        row += 1
    return out


def grains(c, places, colour=SAND, k=0.55, width=0.6):
    for x, y, r in places:
        c.circle((x, y), r, n=28, fill=tint(colour, k), color=colour, width=width, layer=FILL)


assert [round(v, 4) for v in pipe(3.0e-4, 0.015, 30)][:1] == [1.6977] and round(pipe(3.0e-4, 0.015, 30)[3] / 1e5, 2) == 0.70
assert [round(pipe(10 / 3600, d, 1000, 4.5e-5)[3] / 1e3, 1) for d in (0.05, 0.063, 0.08, 0.1)] == [453.4, 143.6, 44.3, 14.9]
assert [round((101.325 - vapour(t)) * 1e3 / density(t) / G, 1) for t in (20, 60, 100)] == [10.1, 8.4, 0.0]

__all__ = ["AMBER", "BACK", "BLUE", "ETA", "FILL", "FULL", "G", "GREEN", "GREY", "HEAT", "MAIN", "MARK", "RHO", "ROSE", "SAND", "STILL", "WET", "bed",
           "cross", "density", "dot", "factor", "flux", "gauge", "grains", "graph", "hatch", "heap", "hook", "math", "needle", "page", "person", "pipe",
           "pump", "random", "rect", "rough_points", "says", "smooth_points", "tank", "ten", "tint", "tube", "valve", "vapour", "words"]
