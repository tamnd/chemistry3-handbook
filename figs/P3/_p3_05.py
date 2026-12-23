"""Shared by the figures of P3, Chapter 5 "Down to Zero": the tables of benzoic acid (1951), butadiene (1945) and ice, their entropies
between the lines, and a few things that come back: the thimble with its crystals, rods of two atoms, springs, small packets.

    S(100.0)                                  # 62.42 J/(mol K), benzoic acid
    ratio(44.0)                               # its heat capacity divided by the temperature
    thimble(c, 6, 2, 1.0)                     # the vessel with the sample, with the middle of its lower side at (6, 2)

The canvas is in centimetres.
"""

import csv
import math
import random

import numpy as np
from _p3 import ENTROPY, GIBBS, GREY, HEAT, MATTER, STOCK, STRUT, WORK, page, tint
from _p3_03 import flame, grey, note, rect, thermo, words

from chb.figlib import physics

R = 8.314462618
COPPER, STEEL, ICE, HYDROGEN = "#C98A54", "#B4BBC4", "#DCEAF7", "#CFE3F5"
CARBON, OXYGEN, NITROGEN, CHLORINE, PROTON = "#4B5563", "#DC2626", "#2563EB", "#16A34A", "#F3F4F6"
YAXIS = r"$C_{p,\mathrm{m}}$ \strut in J/(mol K)"
YRATIO = r"$C_{p,\mathrm{m}}/T$ \strut in J/(mol K$^2$)"


def table(path, *names, state=None):
    """Columns of a data file as a list of tuples, for one state if it is given."""
    with open(path, encoding="utf-8") as f:
        return [tuple(float(r[k]) for k in names) for r in csv.DictReader(f) if state in (None, r.get("state"))]


ACID = "data/P3/benzoic-acid-1951/extract/heat-capacity.csv"
SOLID = table(ACID, "T_K", "Cp_J_per_mol_K", "S_J_per_mol_K", state="solid")
LIQUID = table(ACID, "T_K", "Cp_J_per_mol_K", "S_J_per_mol_K", state="liquid")


def _between(rows, T):
    for a, b in zip(rows, rows[1:]):
        if a[0] <= T <= b[0]:
            return a, b, (T - a[0]) / (b[0] - a[0])
    raise ValueError(f"the table goes from {rows[0][0]:g} to {rows[-1][0]:g} K")


def _cubic(a, b, x):
    """The cubic curve between two lines of a table that has the values and the slopes C/T of both."""
    w = b[0] - a[0]
    sa, sb = (r[1] / r[0] if r[0] else 0.0 for r in (a, b))
    return ((1 + 2 * x) * (1 - x) ** 2 * a[2] + x * (1 - x) ** 2 * w * sa + x * x * (3 - 2 * x) * b[2] + x * x * (x - 1) * w * sb)


def S(T, rows=SOLID):
    """The entropy in the units of the rows."""
    return _cubic(*_between(rows, T))


def C(T, rows=SOLID):
    """The heat capacity, straight between the lines of the table."""
    a, b, x = _between(rows, T)
    return a[1] + x * (b[1] - a[1])


def ratio(T, rows=SOLID):
    """The heat capacity divided by the temperature: straight between the lines of the table, and zero at zero."""
    a, b, x = _between(rows, T)
    ya, yb = (r[1] / r[0] if r[0] else 0.0 for r in (a, b))
    return ya + x * (yb - ya)


def curve(f, x0, x1, n=300):
    """The points (x, f(x)) from x0 to x1."""
    return [(float(x), float(f(float(x)))) for x in np.linspace(x0, x1, n)]


def draw(c, frame, pts, colour, width=1.8, dash="solid"):
    c.path([tuple(frame(*p)) for p in pts], color=colour, width=width, dash=dash)


def under(c, frame, pts, fill, base=0.0):
    """The area between a curve and the axis."""
    q = [(pts[0][0], base), *pts, (pts[-1][0], base)]
    c.path([tuple(frame(*p)) for p in q], closed=True, fill=fill, color=None)


def dot(c, p, colour="ink", r=0.07, hollow=False):
    c.circle(tuple(p), r, n=20, fill="white" if hollow else colour, color=colour, width=1.0)


def top(c, y, text, x=0.1):
    """The name of the upright axis, over it."""
    c.text((x, y), text if "$" in text else STRUT + text, color="mutedtext", pos="right", gap=0)


def crystal(c, x, y, s, turn=0.0, fill="white"):
    """One small white crystal, about s wide."""
    p = [(-0.5, -0.25), (0.35, -0.4), (0.5, 0.1), (0.1, 0.42), (-0.42, 0.25)]
    a, b = math.cos(turn), math.sin(turn)
    c.path([(x + s * (a * u - b * v), y + s * (b * u + a * v)) for u, v in p], closed=True, fill=fill, color="muted", width=0.6)


def heap(c, x0, y0, x1, y1, s=0.2, seed=2):
    """Crystals that fill a box from its floor to y1."""
    rng = random.Random(seed)
    nx, ny = max(1, int((x1 - x0) / (0.8 * s))), max(1, int((y1 - y0) / (0.7 * s)))
    for j in range(ny):
        for i in range(nx):
            x = x0 + (i + 0.5 + rng.uniform(-0.2, 0.2)) * (x1 - x0) / nx
            y = y0 + (j + 0.5 + rng.uniform(-0.2, 0.2)) * (y1 - y0) / ny
            crystal(c, x, y, s, rng.uniform(0, 6))


def thimble(c, x, y, s=1.0, wires=0.0, seed=2):
    """The vessel of thin copper with its crystals, 1.2 s wide and 2.2 s high, with (x, y) the middle of its lower side. wires is the
    length of the two wires that come out of its lid."""
    rect(c, x - 0.6 * s, y, x + 0.6 * s, y + 2.0 * s, tint(COPPER, 0.35), "ink", 1.0)
    rect(c, x - 0.5 * s, y + 0.1 * s, x + 0.5 * s, y + 1.95 * s, "white", None)
    heap(c, x - 0.46 * s, y + 0.14 * s, x + 0.46 * s, y + 1.6 * s, 0.2 * s, seed)
    rect(c, x - 0.66 * s, y + 1.95 * s, x + 0.66 * s, y + 2.15 * s, COPPER, "ink", 0.9)
    if wires:
        for d, col in ((-0.2, HEAT), (0.2, WORK)):
            c.segment((x + d * s, y + 2.15 * s), (x + d * s, y + 2.15 * s + wires), color=col, width=1.6)
    return {"lid": (x + 0.6 * s, y + 2.05 * s), "powder": (x + 0.3 * s, y + 0.8 * s), "wall": (x + 0.55 * s, y + 1.75 * s)}


def rod(c, x, y, turn=0.0, ends=(CARBON, OXYGEN), r=0.2, d=0.36, middle=None):
    """A molecule that is a short rod: two balls at the distance d, with a third one in the middle if `middle` has a colour."""
    u = (math.cos(turn) * d / 2, math.sin(turn) * d / 2)
    c.segment((x - u[0], y - u[1]), (x + u[0], y + u[1]), color="ink", width=2.0)
    for k, col in ((-1, ends[0]), (1, ends[1])):
        c.circle((x + k * u[0], y + k * u[1]), r, n=28, fill=col, color="ink", width=0.7)
    if middle:
        c.circle((x, y), r, n=28, fill=middle, color="ink", width=0.7)


def ball(c, x, y, r, fill, colour="ink", width=0.8):
    c.circle((x, y), r, n=40, fill=fill, color=colour, width=width)


def spring(c, p, q, turns=5, amp=0.1, width=1.0, colour="ink"):
    """A spring from p to q."""
    n = 24 * turns
    dx, dy = q[0] - p[0], q[1] - p[1]
    long = math.hypot(dx, dy)
    u, v = (dx / long, dy / long), (-dy / long, dx / long)
    pts = []
    for k in range(n + 1):
        t = k / n
        a = amp * math.sin(2 * math.pi * turns * t) * min(1, 8 * t, 8 * (1 - t))
        pts.append((p[0] + t * dx + a * v[0], p[1] + t * dy + a * v[1]))
    c.path(pts, color=colour, width=width)


__all__ = ["CARBON", "CHLORINE", "COPPER", "ENTROPY", "GIBBS", "GREY", "HEAT", "HYDROGEN", "ICE", "LIQUID", "MATTER", "NITROGEN", "OXYGEN", "PROTON", "R",
           "SOLID", "STEEL", "STOCK", "STRUT", "WORK", "YAXIS", "YRATIO", "C", "S", "ball", "crystal", "curve", "dot", "draw", "flame", "grey", "heap",
           "note", "page", "physics", "ratio", "rect", "rod", "spring", "table", "thermo", "thimble", "tint", "top", "under", "words"]
