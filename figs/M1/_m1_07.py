"""Shared by the figures of M1, Chapter 7: chain growth with one electron. The constants of the flask at 60 degrees Celsius and what follows
from them, the forty lives of the printed list, half arrows with a wave for the rest of a chain, graphs, and chains of beads.

    d = scheme(c, "polystyrene-end-and-styrene", 1, 0.4, 2.0, rest=(1,))      # the state 1 of a mechanism, its left side at 0.4
    f = graph(c, (0, 1), (0, 20), (1.6, 1.2, 9.0, 5.0), (0, 0.5, 1), (0, 10, 20), "share", "units")
"""

import csv
import math
import random

import numpy as np
from _m1 import CAP, GREY, ONE, RADICAL, RIGHT, STRUT, THREE, TWO, WRONG, bead, box, brackets, chain, cross, hook, link, page, says, tint, unit, walk
from _m1_numbers import GROWTH, INITIATOR, KD, MONOMER, SHARE, flory, radicals

from chb import mechanism as mech
from chb.figlib import BACK, MARK, molecules
from chb.figlib import physics as ph
from chb.figlib.tikz import FILL

AVOGADRO = 6.02214076e23
NAMES = {"styrene": ("styrene", ONE, "solid"), "methyl methacrylate": ("methyl methacrylate", TWO, "dashed"),
         "dodecyl methacrylate": ("dodecyl methacrylate", THREE, "dotted")}


# ------------------------------------------------------------------------------------------ the flask
def life(name):
    """The living chains in mol/L, the mean life in s, the units for each second and the units for each start."""
    kp, kt = GROWTH[name][:2]
    m = radicals(kt)
    tau = 1 / (2 * kt * m)
    return m, tau, kp * MONOMER, kp * MONOMER * tau


LIVES = {k: life(k) for k in GROWTH}
STARTS = 2 * SHARE * KD * INITIATOR                       # births in mol/(L s)
assert round(STARTS * 1e7, 2) == 7.04
assert [round(v[1], 3) for v in LIVES.values()] == [0.042, 0.086, 0.189]
assert [round(v[2]) for v in LIVES.values()] == [228, 559, 858]
assert [round(v[3], 1) for v in LIVES.values()] == [9.7, 48.0, 162.6], [v[3] for v in LIVES.values()]


def runs(monomer):
    """The runs with AIBN: (degrees Celsius, constant of the speed in 1/s, mean length that the paper computed)."""
    with open("data/M1/radicals-at-60/extract/runs.csv", newline="", encoding="utf-8") as f:
        return [(float(r["celsius"]), float(r["k_o_per_s"]), float(r["dp_n_computed"])) for r in csv.DictReader(f)
                if r["monomer"] == monomer and r["initiator"] == "AIBN"]


def throws(seed=1, n=40):
    """The printed list of the lab: throws of a die until n of them are a 6, and the lengths of the lives."""
    dice, d, lives, k = random.Random(seed), [], [], 0
    while len(lives) < n:
        d.append(dice.randint(1, 6))
        k += 1
        if d[-1] == 6:
            lives.append(k)
            k = 0
    return d, lives


# ------------------------------------------------------------------------------------------ words and tables
def words(c, x, y, text, colour="ink", pos="center", **kw):
    """Words on one line at (x, y); a text that starts with $ is math."""
    kw.setdefault("gap", 0)
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, **kw)


def lines(c, x, y, rows, colour="ink", pos="center", leading=0.42):
    """Words on more than one line, with their middle at the height y."""
    for k, t in enumerate(rows):
        words(c, x, y + leading * ((len(rows) - 1) / 2 - k), t, colour, pos)


def panel(c, x0, y0, x1, y1, colour="muted", k=0.94, width=0.8, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=tint(colour, k), color=colour, width=width, layer=FILL, dash=dash)


def arrow(c, p, q, colour="ink", width=1.0, dash="solid"):
    c.path([p, q], color=colour, width=width, arrow="->", dash=dash)


def sheet(c, x, y, widths, rows, high=0.6, left=1):
    """A table with rules, its upper left corner at (x, y) and its head as the first row. The first `left` columns stand at their left side.
    Gives the heights of the rows."""
    total, out = sum(widths), []
    for r, row in enumerate(rows):
        m, a = y - (r + 0.5) * high, x
        for j, (w, t) in enumerate(zip(widths, row, strict=True)):
            if t:
                words(c, a + 0.12 if j < left else a + w / 2, m, t, "mutedtext" if r == 0 else "ink", "right" if j < left else "center")
            a += w
        out.append(m)
        c.segment((x, y - (r + 1) * high), (x + total, y - (r + 1) * high), color="ink" if r in (0, len(rows) - 1) else "light", width=0.9 if r in (0, len(rows) - 1) else 0.6)
    c.segment((x, y), (x + total, y), color="ink", width=0.9)
    return out


# ------------------------------------------------------------------------------------------ graphs
def graph(c, xr, yr, box, xt, yt, x="", y="", xl=None, yl=None, down=0.8, up=0.3, grid=True):
    """A frame with axes and the names of both. xl and yl are the words at the ticks."""
    f = ph.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl, over=0.15, grid=grid)
    x0, y0, x1, y1 = box
    if x:
        words(c, (x0 + x1) / 2, y0 - down, x)
    if y:
        words(c, x0 - 0.1, y1 + up, y, pos="above right")
    return f


def dot(c, p, kind="circle", colour=ONE, r=0.085):
    """A point: a circle, an open circle, a square, an open square or a triangle."""
    x, y = p
    kw = {"color": colour, "width": 1.0, "layer": MARK}
    if kind in ("circle", "open"):
        c.circle((x, y), r, fill=colour if kind == "circle" else "white", **kw)
    elif kind in ("square", "open square"):
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour if kind == "square" else "white", **kw)
    else:
        c.polygon([(x - 1.2 * r, y - r), (x + 1.2 * r, y - r), (x, y + 1.2 * r)], fill=colour, **kw)


def line_fit(points):
    """The straight line of least squares through (x, y): slope and height at zero."""
    x, y = np.array(points, float).T
    a, b = np.polyfit(x, y, 1)
    return float(a), float(b)


# ------------------------------------------------------------------------------------------ mechanisms
def wave(c, p, q, size=0.38, colour="ink"):
    """The wavy line at the end p of the bond that comes from q: here the rest of the chain goes on."""
    u = np.array(p, float) - np.array(q, float)
    u /= np.linalg.norm(u)
    v = np.array([-u[1], u[0]])
    t = np.linspace(-1, 1, 41)
    c.path([tuple(np.array(p) + size / 2 * s * v + 0.055 * math.sin(3 * math.pi * s) * u) for s in t], color=colour, width=1.0)


def scheme(c, name, k, x, y, bond=0.8, rest=(), group=(), letters=(), arrows=True, glow=()):
    """The state k of the mechanism `name` with its left side at x and its middle at y. rest are the atoms where a wave says that the chain goes
    on, group the atoms with the letter R in their place, glow the atoms with a light red spot. Gives the drawing and the function at(number)."""
    m = molecules.mechanism(f"mechanisms/{name}.yaml") if isinstance(name, str) else name
    s = m.states[k - 1]
    d = molecules._place(c, x, y, lambda cc, p: molecules.state(cc, m, k, p, bond=bond, letters=letters, arrows=arrows, pairs=()))

    def at(n):
        return d.at[s.index[n]]

    for n in rest:
        wave(c, at(n), d.at[s.mol._near(s.index[n])[0]])
    for n in group:
        u = at(n) - d.at[s.mol._near(s.index[n])[0]]
        words(c, *(at(n) + 0.2 * u / np.linalg.norm(u)), "R")
    for n in glow:
        c.circle(at(n), 0.34, fill=tint(RADICAL, 0.82), color=None, layer=FILL)
    return d, at


def way(c, x, y, long=0.9, colour="ink"):
    arrow(c, (x, y), (x + long, y), colour, 0.9)
    return x + long


STEP, RISE, RING = 1.05, 0.36, 0.84


def _ring(n, p, up):
    """Six numbers from n on for a ring above or below the point p, and their places."""
    s = 1 if up else -1
    xy = {n: (p[0], p[1] + s * 0.95)}
    for k, (a, b) in enumerate(((-0.866, 0.5), (-0.866, 1.5), (0, 2), (0.866, 1.5), (0.866, 0.5))):
        xy[n + 1 + k] = (p[0] + a * RING, p[1] + s * (0.95 + b * RING))
    return f"[C:{n}]1=[CH:{n + 1}][CH:{n + 2}]=[CH:{n + 3}][CH:{n + 4}]=[CH:{n + 5}]1", xy


def _product(kind):
    """A drawing that no step gives: "side" is a chain whose last unit went in the wrong way round, with the electron on its CH2 group, and "dot" are two
    joined chains with an electron that is too much."""
    r1, a = _ring(4, (2 * STEP, 0), False)
    r2, b = _ring(32, (3 * STEP, RISE), True)
    xy = {1: (0, 0), 2: (STEP, RISE), 3: (2 * STEP, 0), 31: (3 * STEP, RISE), 23: (4 * STEP, 0), **a, **b}
    if kind == "side":
        smiles = f"[CH3:1][CH2:2][CH:3]({r1})[CH:31]({r2})[CH2:23]"
    else:
        smiles, xy[39] = f"[CH3:1][CH2:2][CH:3]({r1})[C:31]({r2})[CH2:23][CH3:39]", (5 * STEP, RISE)
    return mech.mechanism({"id": kind, "name": kind, "states": [{"smiles": smiles, "xy": {k: list(v) for k, v in xy.items()}}]})


WRONG_WAY, WRONG_DOT = _product("side"), _product("dot")


def bow(c, p, q, high, half=True):
    """A curved arrow from p to q over the height `high`, with half a tip for one electron."""
    t = np.linspace(0, 1, 40)
    a, b = np.array(p, float), np.array(q, float)
    m = np.array([a[0] + 0.25 * (b[0] - a[0]), max(a[1], b[1]) + high]), np.array([b[0], max(a[1], b[1]) + high])
    pts = [(1 - s) ** 3 * a + 3 * (1 - s) ** 2 * s * m[0] + 3 * (1 - s) * s * s * m[1] + s ** 3 * b for s in t]
    molecules._tipped(c, np.array(pts), "accent", half=half)


def three(c, wrong):
    """The three steps of the friend: with one mistake in each, or repaired."""
    for k, y in enumerate((8.45, 5.6, 1.85)):
        words(c, 0.35, y + (0 if k == 0 else 1.0), str(k + 1), "mutedtext")
    y = 8.3
    for x, one in ((2.0, True), (6.9, False)):
        for s in (-1, 1):
            words(c, x + 1.4 + s * (0.75 if one else 1.15), y, "R")
            if not one:
                c.circle((x + 1.4 + s * (0.75 if one else 1.15) - s * 0.3, y), 0.055, fill="ink", color=None)
    c.segment((2.0 + 1.4 - 0.52, y), (2.0 + 1.4 + 0.52, y), color="ink", width=0.9)
    if wrong:
        bow(c, (3.4, y + 0.06), (4.15, y + 0.25), 0.45, half=False)
    else:
        bow(c, (3.45, y + 0.06), (4.15, y + 0.25), 0.4)
        bow(c, (3.35, y + 0.06), (2.65, y + 0.25), 0.4)
    way(c, 5.4, y, 0.9)
    c.segment((0.2, 7.55), (13.4, 7.55), color="light", width=0.8)
    name = "polystyrene-end-and-styrene"
    d, _ = scheme(c, name, 1, 0.9, 5.64, bond=0.63, rest=(1,))
    x = way(c, d.box[2] + 0.3, 5.6, 0.9)
    if wrong:
        scheme(c, WRONG_WAY, 1, x + 0.5, 5.64, bond=0.63, rest=(1,), letters=(23,))
    else:
        scheme(c, name, 2, x + 0.5, 5.64, bond=0.63, rest=(1,))
    c.segment((0.2, 3.72), (13.4, 3.72), color="light", width=0.8)
    name = "two-polystyrene-ends-join"
    d, _ = scheme(c, name, 1, 0.9, 1.85, bond=0.62, rest=(1, 39))
    x = way(c, d.box[2] + 0.35, 1.8, 0.9)
    scheme(c, WRONG_DOT if wrong else name, 1 if wrong else 2, x + 0.5, 1.85, bond=0.62, rest=(1, 39))


# ------------------------------------------------------------------------------------------ chains of beads in a row
def living(c, x, y, n, step=0.24, r=0.09, start=True, end="*", colour="ink"):
    """A row of n units with its left side at x: the piece of the starter as a grey square, the units, and * for the end with one electron.
    Gives the place of the last unit."""
    places = [(x + (k + 1) * step, y) for k in range(n)]
    first = (x, y)
    if start:
        c.path([first, *places], color=colour, width=1.0)
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=GREY, color=GREY, width=0.6)
    elif n > 1:
        c.path(places, color=colour, width=1.0)
    for p in places:
        bead(c, p, "a", r)
    last = places[-1] if places else first
    if end == "*":
        c.circle((last[0] + step, y), 0.75 * r, fill=RADICAL, color=RADICAL, width=0.4)
    return last


__all__ = ["AVOGADRO", "BACK", "CAP", "FILL", "GREY", "GROWTH", "INITIATOR", "KD", "LIVES", "MARK", "MONOMER", "NAMES", "ONE", "RADICAL", "RIGHT", "SHARE",
           "STARTS", "THREE", "TWO", "WRONG", "WRONG_WAY", "arrow", "bead", "box", "brackets", "chain", "cross", "dot", "flory", "graph", "hook", "line_fit", "lines", "link", "living",
           "page", "panel", "radicals", "runs", "says", "scheme", "sheet", "three", "throws", "tint", "unit", "walk", "wave", "way", "words"]
