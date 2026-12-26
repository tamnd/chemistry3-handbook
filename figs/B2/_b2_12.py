"""Shared by the figures of B2, Chapter 12: atoms with a mark for "was in the water", photons, the ladder of the Z, the pattern of the flashes,
rows of carbon beads, chains of a sugar, tables and graphs.

    water(c, 2.0, 3.0, mark=True); co2(c, 4.0, 3.0)
    photon(c, (1.0, 4.0), (2.0, 3.0), RED)
    beads(c, 1.0, 2.0, 5, labelled=(2,))
    at = ladder(c, (1.35, 0.35, 13.2, 8.3)); station(c, at("water"))     # the ladder in volts; at(name) is the place of a station
"""

# The figures take the names of _b2 from here.
# ruff: noqa: F401
import math

import numpy as np
from _b2 import (CARBON, ELECTRON, GIBBS, GREY, LABEL, PHOSPHATE, PROTON, RIGHT, STRUT, WRONG, adp, atp, carbon, cross, hook, page,
                 phosphate, proton, sign, tint, tray)

from chb.figlib import BACK, MARK
from chb.figlib import physics as ph
from chb.figlib.tikz import FILL

RED, BLUE, FAR = "#B91C1C", "#1D4ED8", "#7F1D1D"
LEAF, LUMEN, WALL = "#4D7C0F", "#C2410C", "#6B7280"
OXYGEN, SUN = "#B91C1C", "#B45309"
PHOTON = 119630.0                        # kJ/mol times nm
FARADAY = 96.485                         # kJ for a mole of electrons and a volt


def energy(nm):
    """kJ for a mole of photons."""
    return PHOTON / nm


assert [round(energy(x)) for x in (450, 660, 680, 700)] == [266, 181, 176, 171]
assert round(energy(680) / FARADAY, 2) == 1.82


# ------------------------------------------------------------------------------------------ words, tables, graphs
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


def bow(c, p, q, high=0.4, colour="ink", width=1.0, n=24, dash="solid"):
    """An arrow in a bow from p to q; high is its height to the left of the way."""
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u, v = ((q[0] - p[0]) / d, (q[1] - p[1]) / d), (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
    pts = [(p[0] + t * d * u[0] + 4 * high * t * (1 - t) * v[0], p[1] + t * d * u[1] + 4 * high * t * (1 - t) * v[1]) for t in np.linspace(0, 1, n)]
    c.path(pts, color=colour, width=width, arrow="->", dash=dash)


def sheet(c, x, y, widths, rows, high=0.6, left=1):
    """A table with rules, its upper left corner at (x, y) and its head as the first row. Gives the heights of the rows."""
    total, out = sum(widths), []
    for r, row in enumerate(rows):
        m, a = y - (r + 0.5) * high, x
        for j, (w, t) in enumerate(zip(widths, row, strict=True)):
            if t:
                words(c, a + 0.12 if j < left else a + w / 2, m, t, "mutedtext" if r == 0 else "ink", "right" if j < left else "center")
            a += w
        out.append(m)
        edge = r in (0, len(rows) - 1)
        c.segment((x, y - (r + 1) * high), (x + total, y - (r + 1) * high), color="ink" if edge else "light", width=0.9 if edge else 0.6)
    c.segment((x, y), (x + total, y), color="ink", width=0.9)
    return out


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


def bars(c, f, values, colour, w=0.3, x0=1):
    """A bar for each value at x0, x0 + 1, ... in the frame f."""
    for k, v in enumerate(values):
        if v > 1e-6:
            (a, b), (d, e) = f(x0 + k - w, 0), f(x0 + k + w, v)
            c.polygon([(a, b), (d, b), (d, e), (a, e)], fill=tint(colour, 0.35), color=colour, width=0.7)


# ------------------------------------------------------------------------------------------ atoms, photons, beads
def atom(c, x, y, name, mark=False, r=None):
    """An atom with its letter. A ring around it means that it is marked."""
    r = r or {"H": 0.17, "C": 0.24, "O": 0.26}[name]
    if mark:
        c.circle((x, y), r + 0.09, fill="white", color="ink", width=1.3)
    ink = {"H": "#FFFFFF", "C": "#374151", "O": tint(OXYGEN, 0.7)}[name]
    c.circle((x, y), r, fill=ink, color="#374151", width=0.8)
    c.text((x, y), r"\footnotesize " + name, color="white" if name == "C" else "ink", gap=0)


def water(c, x, y, mark=False, h=False):
    """H2O. mark rings its oxygen atom, h its two hydrogen atoms."""
    atom(c, x, y, "O", mark)
    for s in (-1, 1):
        atom(c, x + (0.37 if mark else 0.33) * s, y - (0.3 if mark else 0.26), "H", h)


def co2(c, x, y, mark=(False, False)):
    for s, m in zip((-1, 1), mark, strict=True):
        atom(c, x + 0.47 * s, y, "O", m)
    atom(c, x, y, "C")


def o2(c, x, y, mark=(True, True)):
    for s, m in zip((-1, 1), mark, strict=True):
        atom(c, x + 0.27 * s, y, "O", m)


def ch2o(c, x, y, h=False, mark=False):
    """The unit CH2O of a sugar."""
    for s in (-1, 1):
        atom(c, x + 0.36 * s, y - 0.28, "H", h)
    atom(c, x, y + 0.45, "O", mark)
    atom(c, x, y, "C")


def photon(c, p, q, colour=RED, waves=4, size=0.1, width=1.4):
    """A packet of light that flies from p to q: a wave with a head."""
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    end = d - 0.24
    pts = [(p[0] + s * u[0] - size * math.sin(2 * math.pi * waves * s / end) * u[1], p[1] + s * u[1] + size * math.sin(2 * math.pi * waves * s / end) * u[0])
           for s in np.linspace(0, end, 24 * waves + 1)]
    c.path(pts, color=colour, width=width)
    c.arrow((q[0] - 0.26 * u[0], q[1] - 0.26 * u[1]), q, color=colour, width=width)


def beads(c, x, y, n, labelled=(), step=0.34, r=0.13):
    """A chain of n carbon atoms from x on. Gives the places."""
    places = [(x + k * step, y) for k in range(n)]
    if n > 1:
        c.segment(places[0], places[-1], color=CARBON, width=1.3)
    for k, p in enumerate(places):
        carbon(c, *p, labelled=k in labelled, r=r)
    return places


def electron(c, x, y, r=0.085):
    c.circle((x, y), r, fill=ELECTRON, color=ELECTRON, width=0.6, layer=MARK)


def stem(c, x, y, rows, bonds, high=0.56, wide=0.0, labelled=()):
    """A sugar as a column: rows are the groups from the top on, with the letter C at x; each is (left, right) of the C. bonds are 1 or 2.
    Gives the places of the carbon atoms."""
    out = []
    for k, (a, b) in enumerate(rows):
        v = y - k * high
        out.append((x, v))
        if k in labelled:
            c.circle((x, v), 0.23, fill="white", color=LABEL, width=1.4)
        words(c, x, v, "C", LABEL if k in labelled else "ink")
        if a:
            words(c, x - 0.1, v, a, pos="left")
        if b:
            words(c, x + 0.07, v, b, pos="right")
    for k, b in enumerate(bonds):
        p, q = y - k * high - 0.2, y - (k + 1) * high + 0.2
        for s in ((0,) if b == 1 else (-0.045, 0.045)):
            c.segment((x + s, p), (x + s, q), color="ink", width=1.0)
    return out


def oxo(c, x, y):
    """A =O to the right of the C at (x, y)."""
    for s in (-0.045, 0.045):
        c.segment((x + 0.2, y + s), (x + 0.48, y + s), color="ink", width=1.0)
    words(c, x + 0.68, y, "O")


# ------------------------------------------------------------------------------------------ the collector
# The first copy of the residue OEX in the entry 3WU2 of the Protein Data Bank, in angstroms, moved to its middle and turned so that no atom hides another one.
CLUSTER = (("O1", 2.183, -0.466, 0.460), ("Ca1", 0.662, 0.452, 2.054), ("Mn1", 1.470, -1.891, -0.485), ("O2", 0.096, 1.649, -0.102), ("Mn2", 1.857, 0.888, -1.084),
           ("O3", 0.805, -0.813, -1.814), ("Mn3", -0.951, 0.273, -0.957), ("O4", -2.468, 1.329, -0.065), ("Mn4", -2.949, -0.285, 1.173), ("O5", -0.704, -1.136, 0.819))
EDGES = tuple((i, j) for i in range(10) for j in range(10) if CLUSTER[i][0][0] == "O" and CLUSTER[j][0][0] != "O" and math.dist(CLUSTER[i][1:], CLUSTER[j][1:]) < 2.7)
assert len(EDGES) == 15


# ------------------------------------------------------------------------------------------ the ladder
VOLTS = {"water": 0.82, "hole2": 1.25, "lifted2": -0.57, "quinone": -0.05, "plastocyanin": 0.37, "hole1": 0.57, "lifted1": -1.2,
         "ferredoxin": -0.42, "nadph": -0.32}
assert round(VOLTS["hole2"] - energy(680) / FARADAY, 2) == -0.57
assert round(VOLTS["lifted1"] + energy(700) / FARADAY, 2) == 0.57
PLACE = {"water": 0.045, "hole2": 0.17, "lifted2": 0.17, "quinone": 0.34, "plastocyanin": 0.505, "hole1": 0.62, "lifted1": 0.62, "ferredoxin": 0.78, "nadph": 0.93}


def ladder(c, box, low=-1.5, high=1.5):
    """The axis of the potentials: the negative end is above. Gives the function (station) -> place."""
    x0, y0, x1, y1 = box
    f = lambda v: y0 + (high - v) / (high - low) * (y1 - y0)
    c.arrow((x0, y0), (x0, y1 + 0.2), color="ink", width=0.9)
    for v in (1.0, 0.5, 0.0, -0.5, -1.0):
        c.segment((x0 - 0.08, f(v)), (x0 + 0.08, f(v)), color="ink", width=0.8)
        c.segment((x0 + 0.08, f(v)), (x1, f(v)), color="#E5E7EB", width=0.6, layer=BACK)
        words(c, x0 - 0.15, f(v), "0" if v == 0 else ("$+" if v > 0 else "$-") + f"{abs(v):.1f}$", pos="left")
    return lambda name: (x0 + PLACE[name] * (x1 - x0), f(VOLTS[name]))


def station(c, p, open_=False, colour=ELECTRON, w=0.62):
    """A place on the ladder: a short thick line, dashed when nobody measured it."""
    c.segment((p[0] - w / 2, p[1]), (p[0] + w / 2, p[1]), color=colour, width=2.4, dash="dashed" if open_ else "solid")


def lift(c, p, q, colour=RED, on=True):
    """The way up at a centre."""
    c.arrow((p[0], p[1] + 0.09), (q[0], q[1] - 0.09), color=colour if on else "#B9BEC6", width=2.4 if on else 1.4, dash="solid" if on else "dashed")


# ------------------------------------------------------------------------------------------ the flashes
def flashes(n, start=1, miss=0.10, twice=0.0):
    """O2 for each centre at the flashes 1 to n, and the shares of the states after each flash. twice is the share that one flash moves by two steps."""
    s = [0.0] * 4
    s[start] = 1.0
    gas, states = [], []
    for _ in range(n):
        gas.append(s[3] * (1 - miss) + s[2] * twice)
        s = [s[k] * miss + s[k - 1] * (1 - miss - twice) + s[k - 2] * twice for k in range(4)]
        states.append(tuple(s))
    return gas, states


assert [round(v, 3) for v in flashes(4)[0]] == [0, 0, 0.729, 0.219]

__all__ = [n for n in dir() if not n.startswith("__")]
