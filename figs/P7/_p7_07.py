"""Shared by the figures of P7, Chapter 7: the hill and its tilt, the inverse of the equation, the readings of the fuel cell, the
ladder of hydrogen on thirteen metals, the voltages of the lab, and an axis with powers of ten."""

import csv
import math
import os

from _p7 import CATION, GREY, METAL, OXIDIZED, REDUCED, STRUT, tint
from _p7_01 import ROOT, names
from _p7_numbers import F, butler_volmer, heat

from chb.figlib import BACK, MARK

TAFEL = 1000 * 2 * math.log(10) * heat()                      # mV for a factor of ten, one electron, alpha = 0.5, 25 degrees Celsius
assert round(TAFEL, 1) == 118.3


# ------------------------------------------------------------------------------------------ the hill
def heights(eta=0.0, alpha=0.5, rest=50.0):
    """(left side, top, right side) of the hill in kJ/mol. Left stands the oxidized form with its electron in the metal."""
    push = F * eta / 1000
    return -push, rest - (1 - alpha) * push, 0.0


assert [round(v, 1) for v in heights(0.2)] == [-19.3, 40.4, 0.0]


def hill(left, top, right, at=0.5, n=80):
    """The hill as points (x, energy) with x from 0 to 1: two flat ends and a smooth way over the top, which stands at `at`. The shape
    is a drawing; only the three heights are computed."""
    a, b = 0.14, 0.86
    out = [(0.0, left)]
    for k in range(n + 1):
        u = k / n
        out.append((a + u * (at - a), left + (top - left) * (1 - math.cos(math.pi * u)) / 2))
    for k in range(1, n + 1):
        u = k / n
        out.append((at + u * (b - at), top + (right - top) * (1 - math.cos(math.pi * u)) / 2))
    out.append((1.0, right))
    return out


def draw_hill(c, put, eta=0.0, alpha=0.5, at=None, color="ink", width=1.6, dash="solid", ends=True, three=None):
    """One hill. put(x, energy) gives the place on the page. The two flat ends have the colours of the two forms."""
    left, top, right = three or heights(eta, alpha)
    pts = [put(*p) for p in hill(left, top, right, 0.32 + 0.36 * alpha if at is None else at)]
    c.path(pts, color=color, width=width, dash=dash)
    if ends:
        c.segment(put(0.0, left), put(0.14, left), color=OXIDIZED, width=3.0)
        c.segment(put(0.86, right), put(1.0, right), color=REDUCED, width=3.0)
    return left, top, right


# ------------------------------------------------------------------------------------------ the equation read backwards
def push_for(ratio, alpha=0.5, celsius=25.0):
    """The overpotential in volts that gives the current ratio = j/j0."""
    low, high = -3.0, 3.0
    for _ in range(100):
        m = (low + high) / 2
        low, high = (m, high) if butler_volmer(m, alpha, celsius) < ratio else (low, m)
    return (low + high) / 2


assert round(1000 * push_for(10), 1) == 118.8 and round(1000 * push_for(-2500, 0.4)) == -503


# ------------------------------------------------------------------------------------------ tables
def _table(*path):
    with open(os.path.join(ROOT, "data", *path), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


def loads():
    """The fifteen loads of the fuel cell: (A/cm^2, mV), each the mean of the way down and the way up."""
    ways = {"down": [], "up": []}
    for r in _table("P7", "fuel-cell-curve", "extract", "load-points.csv"):
        if r["direction"] in ways:
            ways[r["direction"]].append((float(r["j_A_cm2"]), 1000 * float(r["U_V"])))
    down, up = sorted(ways["down"]), sorted(ways["up"])
    return [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(down, up, strict=False)]


def line(points):
    """The best straight line: (slope, height at x = 0)."""
    n = len(points)
    mx, my = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    k = sum((p[0] - mx) * (p[1] - my) for p in points) / sum((p[0] - mx) ** 2 for p in points)
    return k, my - k * mx


def steps(points):
    """The slope of each step for a factor of ten against the mean current: points are (current, voltage)."""
    return [((a[0] + b[0]) / 2, (a[1] - b[1]) / math.log10(b[0] / a[0])) for a, b in zip(points, points[1:], strict=False)]


# lg of the exchange current density of hydrogen in A/cm^2 in sulfuric acid, from the reference wikipediaexchange2026
LADDER = (("palladium", -3.0), ("platinum", -3.1), ("rhodium", -3.6), ("iridium", -3.7), ("nickel", -5.2), ("gold", -5.4), ("tungsten", -5.9),
          ("niobium", -6.8), ("titanium", -8.2), ("cadmium", -10.8), ("manganese", -10.9), ("lead", -12.0), ("mercury", -12.3))


# ------------------------------------------------------------------------------------------ the lab with seven groups
GROUPS = (5000, 3000, 2000, 1000, 500, 1000 / 3, 200)


def strips(ohm, start=900.0, slope=120.0, inner=150.0):
    """(mA, mV) of the two strips behind a group of `ohm`: the voltage falls by slope for a factor of ten from 1 microampere on."""
    low, high = 1e-3, 50.0
    for _ in range(100):
        m = (low + high) / 2
        low, high = (m, high) if start - slope * math.log10(1000 * m) - inner * m > ohm * m else (low, m)
    return low, low * ohm


assert [round(strips(r)[1], 1) for r in GROUPS] == [629.2, 594.6, 563.7, 500.9, 422.2, 368.8, 296.8]


# ------------------------------------------------------------------------------------------ axes
def powers(low, high, plain=False, every=1):
    """The labels of an axis whose numbers are powers of ten, from low to high."""
    said = {-2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1000"}
    return [(said[k] if plain else (f"10^{{{k}}}" if k else "1")) if (k - low) % every == 0 else "" for k in range(low, high + 1)]


def minor(c, f, low, high, top=None):
    """Thin lines at 2 to 9 between the powers of ten of the horizontal axis, up to the value top."""
    top = f.yr[1] if top is None else top
    for k in range(low, high):
        for m in range(2, 10):
            x = k + math.log10(m)
            c.segment(f(x, f.yr[0]), f(x, top), color="light", width=0.25, layer=BACK)


def side_name(c, x, y, words, color="ink"):
    """The name of a vertical axis above its upper end."""
    c.text((x, y), STRUT + words, pos="above right", color=color, gap=0)


def grid(c, x, y, widths, rows, h=0.72, head=True):
    """A table drawn from its upper left corner (x, y): widths are those of the columns, rows are lists of words. The first column stands
    at its left end, the others in the middle. An empty string is a free place for the reader."""
    right, low = x + sum(widths), y - h * len(rows)
    for k in range(len(rows) + 1):
        strong = k in (0, len(rows)) or (head and k == 1)
        c.segment((x, y - h * k), (right, y - h * k), color="ink" if strong else "light", width=0.9 if strong else 0.5)
    for k, row in enumerate(rows):
        at = x
        for m, (w, words) in enumerate(zip(widths, row, strict=True)):
            if words:
                p = (at + (0.12 if m == 0 else w / 2), y - h * (k + 0.5))
                c.text(p, STRUT + (r"\textbf{" + words + "}" if head and k == 0 else words), pos="right" if m == 0 else "center", gap=0)
            at += w
    return low


# ------------------------------------------------------------------------------------------ silver in water that holds its ions
def atom(c, x, y, r=0.25, marked=False):
    """One atom of the metal: a grey disc, dark when it is marked."""
    c.circle((x, y), r, color=METAL, width=0.7, fill=METAL if marked else tint(METAL, 0.75), layer=MARK)


def silver_ion(c, x, y, r=0.25, marked=False):
    """One silver ion with its plus sign, dark when it is marked."""
    c.circle((x, y), r, color=CATION, width=1.0, fill=CATION if marked else tint(CATION, 0.85), layer=MARK)
    pen = "white" if marked else CATION
    c.segment((x - 0.5 * r, y), (x + 0.5 * r, y), color=pen, width=1.0, layer=MARK)
    c.segment((x, y - 0.5 * r), (x, y + 0.5 * r), color=pen, width=1.0, layer=MARK)


def crystal(c, x, y, columns, rows, r=0.25, marked=()):
    """Atoms in rows and columns; the lower left atom has its middle at (x, y). marked holds the pairs (column, row) with a mark."""
    for i in range(columns):
        for k in range(rows):
            atom(c, x + 2 * r * i, y + 2 * r * k, r, (i, k) in marked)


__all__ = ["BACK", "F", "GREY", "GROUPS", "LADDER", "TAFEL", "atom", "butler_volmer", "crystal", "draw_hill", "grid", "heat", "heights", "hill", "line", "loads",
           "minor", "names", "powers", "push_for", "side_name", "silver_ion", "steps", "strips"]
