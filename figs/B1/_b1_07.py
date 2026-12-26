"""Shared by the figures of B1, Chapter 7: a graph in centimetres, energy profiles through given stations, curved arrows, and the pocket with the
three side chains of chymotrypsin in each of its states.

    at = graph(c, 1.5, 1.0, 9.0, 5.0, (0, 14), (0, 1), range(0, 15, 2), (0, 0.5, 1), "pH", "share")
    c.path(way([(0, 0), (3, 90), (6, -12)], at))              # flat at each station, with the top at x = 3
    scene(c, 0.2, 0.6, "S0", arrows="act1")                   # one state of the pocket, 6.4 cm wide and 5 cm high
"""

import math

import numpy as np
from _b1 import MINUS, PLUS, POLAR, PROTEIN, STRUT, tint
from _b1_numbers import T25, thermal

GREY = "#6B7280"
STAR = "#B45309"                                           # the oxygen of the water, always with a star beside it
RT = thermal(T25)
HOUR, YEAR = 3600.0, 3.156e7                               # seconds
FORTY = math.log(2) / (400 * YEAR)                         # 1/s: half of the links open after 400 years
assert round(math.log(1 / FORTY) * RT, 1) == 58.6 and round(1 / FORTY / 1e10, 1) == 1.8


# ------------------------------------------------------------------------------------------------------------ graphs
def graph(c, x, y, w, h, xr, yr, xt, yt, xlabel, ylabel="", grid=True, fx=str, fy=str):
    """Axes in centimetres with the corner at (x, y). Gives the map from numbers to the page."""
    def at(a, b):
        return x + w * (a - xr[0]) / (xr[1] - xr[0]), y + h * (b - yr[0]) / (yr[1] - yr[0])
    for t in xt:
        p = at(t, yr[0])
        if grid and t != xr[0]:
            c.segment(p, (p[0], y + h), color="light", width=0.6)
        c.text(p, fx(t), pos="below", gap=4)
    for t in yt:
        p = at(xr[0], t)
        if grid and t != yr[0]:
            c.segment(p, (x + w, p[1]), color="light", width=0.6)
        c.text(p, fy(t), pos="left", gap=4)
    c.path([(x, y + h), (x, y), (x + w, y)], color="ink", width=1.0)
    c.text((x + w / 2, y - 0.75), STRUT + xlabel, color="mutedtext")
    if ylabel:
        c.text((x, y + h + 0.3), STRUT + ylabel, pos="right", color="mutedtext", gap=0)
    return at


def way(stations, at=None, n=40):
    """A curve through (x, energy) stations with a level tangent at each of them."""
    out = [stations[0]]
    for (x0, e0), (x1, e1) in zip(stations, stations[1:]):
        out += [(x0 + (x1 - x0) * i / n, e0 + (e1 - e0) * (1 - math.cos(math.pi * i / n)) / 2) for i in range(1, n + 1)]
    return [at(*p) for p in out] if at else out


def frame(c, x, y, w, h, words=True):
    """The two axes of a profile without numbers. Gives nothing: the caller has its own map."""
    c.arrow((x, y), (x + w, y), color="ink", width=1.0)
    c.arrow((x, y), (x, y + h), color="ink", width=1.0)
    if words:
        c.text((x + w / 2, y - 0.12), STRUT + "way of the reaction", pos="below", color="mutedtext", gap=1)
        c.text((x + 0.1, y + h), STRUT + "energy", pos="right", color="mutedtext", gap=2)


def height(c, x, low, top, words, colour="ink", side="right", both=True):
    """An arrow for a difference of two heights, with its words beside the middle."""
    c.arrow((x, low), (x, top), color=colour, width=1.3, both=both)
    c.text((x, (low + top) / 2), words, pos=side, color=colour, gap=3)


def bend(c, p, q, by=0.4, colour="accent", width=1.4, arrow="->", start=0.0, stop=0.0, n=24):
    """A curved arrow from p to q. by is the height of the curve over the straight line, to the left of the way for by > 0. start and stop cut
    off a piece at the ends, in cm along the curve."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + 2 * by * np.array([-d[1], d[0]]) / np.linalg.norm(d)
    t = np.linspace(0, 1, 200)[:, None]
    pts = (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t ** 2 * q
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))])
    keep = np.linspace(start, s[-1] - stop, n)
    c.path(np.stack([np.interp(keep, s, pts[:, k]) for k in (0, 1)], axis=1), color=colour, width=width, arrow=arrow)


def star(c, x, y, r=0.13, colour=STAR):
    """A small star with five points."""
    c.polygon([(x + (r if k % 2 == 0 else 0.42 * r) * math.cos(math.radians(90 + 36 * k)),
                y + (r if k % 2 == 0 else 0.42 * r) * math.sin(math.radians(90 + 36 * k))) for k in range(10)], fill=colour, color=None)


# ------------------------------------------------------------------------------------------------ letters and bonds
def bond(c, p, q, order=1, cut=(0.0, 0.0), color="ink", width=1.1, side=0):
    """A bond from p to q. cut takes a piece off at each end. The second line of a double bond lies to the left of the way for side=1, to the right
    for side=-1, and both lie beside the axis for side=0."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    a, b = p + cut[0] * u, q - cut[1] * u
    if order == 1:
        c.segment(a, b, color=color, width=width)
    elif side == 0:
        for s in (-0.05, 0.05):
            c.segment(a + s * n, b + s * n, color=color, width=width)
    else:
        c.segment(a, b, color=color, width=width)
        e = 0.1 * u
        c.segment(a + 0.1 * side * n + (0 if cut[0] else e), b + 0.1 * side * n - (0 if cut[1] else e), color=color, width=width)


def wedge(c, p, q, way, cut=0.0, width=0.2, colour="ink"):
    """A bond from p to q that comes towards you (way 1, a full wedge) or goes away from you (way -1, short lines). cut leaves room for a letter at q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n, q = np.array([-u[1], u[0]]), q - cut * u
    if way > 0:
        c.polygon([p, q + width / 2 * n, q - width / 2 * n], fill=colour, color=None)
        return
    m = max(4, round(np.linalg.norm(q - p) / 0.13))
    for k in range(1, m + 1):
        a, s = p + (q - p) * k / m, width / 2 * k / m
        c.segment(a - s * n, a + s * n, color=colour, width=1.0)


def pair(c, p, angle, r=0.21, colour="ink"):
    """A lone pair at the distance r from the middle of a letter."""
    a = math.radians(angle)
    m, n = (p[0] + r * math.cos(a), p[1] + r * math.sin(a)), (-math.sin(a), math.cos(a))
    for s in (-0.05, 0.05):
        c.circle((m[0] + s * n[0], m[1] + s * n[1]), 0.028, n=16, fill=colour, color=None)
    return m


def letter(c, p, word, colour="ink"):
    c.label(p, rf"\mathrm{{{word}}}", pos="center", color=colour)


def beside(c, p, word, left=False, colour="ink", w=0.22):
    """Letters whose heavy letter stands at p: "OH" to the right, "HO" with left=True."""
    c.label((p[0] + (w / 2 if left else -w / 2), p[1]), rf"\mathrm{{{word}}}", pos="left" if left else "right", color=colour, gap=0)


# ------------------------------------------------------------------------------------- the pocket of chymotrypsin
# The places in centimetres from the lower left corner of a scene. The three side chains hang from the protein above
CUT = 0.17
AT = {"C": (1.45, 2.75), "O": (1.45, 3.62), "R": (0.5, 2.3), "N": (1.45, 1.8), "R2": (0.75, 1.25),
      "OS": (2.45, 2.75), "HS": (2.95, 2.52), "OW": (2.3, 1.6), "HW": (2.85, 1.85), "HW2": (2.3, 1.05), "OT": (1.45, 1.8),
      "NE": (3.62, 2.24), "CE": (4.12, 1.88), "ND": (4.62, 2.24), "CG": (4.43, 2.82), "CD": (3.81, 2.82), "HN": (3.12, 2.08), "HD": (5.1, 2.08),
      "OA": (5.68, 1.88), "CA": (6.05, 2.36), "OB": (6.42, 1.88)}
CEILING = 4.35                                             # the lower edge of the protein above the side chains
STATES = {"S0", "S1", "S2", "S3", "S4", "S5"}
# S0 the amide in the pocket, S1 the first short stop, S2 the ester and the amine that leaves, S3 the ester and water, S4 the second short stop,
# S5 the acid group that leaves


def scene(c, x, y, state, arrows="", leave=(), names=True):
    """One state of the pocket with its lower left corner at (x, y), 6.6 cm wide and 5 cm high. arrows is the state whose arrows are drawn, and leave
    are numbers of arrows (from 0) to leave out."""
    if state not in STATES:
        raise ValueError(state)
    p = {k: (x + a, y + b) for k, (a, b) in AT.items()}
    top = y + CEILING
    full = state in ("S1", "S4")                           # histidine has the second proton
    his = PLUS if full else POLAR
    c.polygon([(x + 0.3, top), (x + 6.6, top), (x + 6.6, top + 0.6), (x + 0.3, top + 0.6)], fill=tint(PROTEIN, 0.82), color=None)
    if names:
        for q, word in ((2.72, "Ser 195"), (4.45, "His 57"), (5.95, "Asp 102")):
            c.text((x + q, top + 0.3), STRUT + word)
    # two N-H of the backbone over the oxygen
    for s in (-1, 1):
        n, h = (p["O"][0] + 0.55 * s, top + 0.28), (p["O"][0] + 0.4 * s, top - 0.18)
        letter(c, n, "N", PROTEIN)
        letter(c, h, "H", PROTEIN)
        bond(c, n, h, 1, (0.15, 0.13), PROTEIN)
        if state != "S5":
            c.segment(_go(h, p["O"], 0.15), _go(p["O"], h, 0.2), color=PROTEIN, width=1.4, dash="dotted")
    # aspartate
    c.path([p["CA"], (p["CA"][0], top)], color=MINUS, width=1.1)
    bond(c, p["CA"], p["OA"], 1, (0, CUT), MINUS)
    bond(c, p["CA"], p["OB"], 2, (0, CUT), MINUS)
    beside(c, p["OA"], "O", colour=MINUS)
    c.label((p["OA"][0] - 0.04, p["OA"][1] - 0.3), "-", pos="center", color=MINUS)
    beside(c, p["OB"], "O", colour=MINUS)
    # histidine: two double bonds, CG-CD and one of the two C-N
    ring = ["NE", "CE", "ND", "CG", "CD"]
    middle = (x + 4.12, y + 2.4)
    for i, a in enumerate(ring):
        b = ring[(i + 1) % 5]
        double = {a, b} in ({"CG", "CD"}, {"NE", "CE"})
        cut = (CUT if a in ("NE", "ND") else 0, CUT if b in ("NE", "ND") else 0)
        u, v = np.subtract(p[b], p[a]), np.subtract(middle, p[a])
        bond(c, p[a], p[b], 2 if double else 1, cut, his, side=1 if u[0] * v[1] - u[1] * v[0] > 0 else -1)
    for a in ("NE", "ND"):
        letter(c, p[a], "N", his)
    letter(c, p["HD"], "H", his)
    bond(c, p["ND"], p["HD"], 1, (CUT, 0.13), his)
    c.segment(_go(p["HD"], p["OA"], 0.16), _go(p["OA"], p["HD"], 0.18), color="mutedtext", width=1.4, dash="dotted")
    c.path([p["CG"], (p["CG"][0] + 0.22, p["CG"][1] + 0.45), (p["CG"][0] + 0.22, top)], color=his, width=1.1)
    if full:
        letter(c, p["HN"], "H", his)
        bond(c, p["NE"], p["HN"], 1, (CUT, 0.13), his)
        c.label(middle, "+", pos="center", color=his)
    else:
        pair(c, p["NE"], 198, colour=his)
    # serine
    free = state in ("S0", "S5")                           # its oxygen has its own H
    c.path([_go(p["OS"], (p["OS"][0] + 0.25, top - 0.6), CUT), (p["OS"][0] + 0.25, top - 0.6), (p["OS"][0] + 0.25, top)], color=POLAR, width=1.1)
    beside(c, p["OS"], "O", colour=POLAR)
    if free:
        letter(c, p["HS"], "H", POLAR)
        bond(c, p["OS"], p["HS"], 1, (CUT, 0.13), POLAR)
        c.segment(_go(p["HS"], p["NE"], 0.16), _go(p["NE"], p["HS"], 0.27), color="mutedtext", width=1.4, dash="dotted")
        pair(c, p["OS"], 180, colour=POLAR)
    else:
        bond(c, p["C"], p["OS"], 1, (0, CUT))
        pair(c, p["OS"], -70, colour=POLAR)
    # the substrate
    if state == "S5":
        _acid(c, x, y)
    else:
        letter(c, p["R"], "R")
        bond(c, p["C"], p["R"], 1, (0, 0.16))
        letter(c, p["O"], "O", MINUS if full else "ink")
        if full:
            c.label((p["O"][0] + 0.24, p["O"][1] + 0.1), "-", pos="center", color=MINUS)
            pair(c, p["O"], 180, colour=MINUS)
        bond(c, p["C"], p["O"], 1 if full else 2, (0, CUT))
    if state in ("S0", "S1"):
        bond(c, p["C"], p["N"], 1, (0, CUT))
        beside(c, p["N"], "HN", left=True)
        bond(c, p["N"], (p["N"][0] + 0.1, p["N"][1] - 0.75), 1, (CUT, 0.18))
        c.label((p["N"][0] + 0.12, p["N"][1] - 0.78), "R'", pos="center")
        pair(c, p["N"], 0)
    if state == "S1":
        c.segment(_go(p["HN"], p["N"], 0.16), _go(p["N"], p["HN"], 0.3), color="mutedtext", width=1.4, dash="dotted")
    if state == "S2":
        q = (x + 1.55, y + 1.0)
        c.label((q[0], q[1]), r"\mathrm{H_2N{-}R'}", pos="center")
        bend(c, (q[0] + 0.75, q[1]), (q[0] + 1.6, q[1] - 0.2), 0.12, colour="mutedtext", width=1.2)
    if state == "S3":
        letter(c, p["OW"], "O")
        star(c, p["OW"][0] - 0.28, p["OW"][1] - 0.12)
        for h, k in (("HW", 1), ("HW2", 1)):
            letter(c, p[h], "H")
            bond(c, p["OW"], p[h], k, (CUT, 0.13))
        pair(c, p["OW"], 120)
        c.segment(_go(p["HW"], p["NE"], 0.16), _go(p["NE"], p["HW"], 0.27), color="mutedtext", width=1.4, dash="dotted")
    if state == "S4":
        letter(c, p["OT"], "O")
        star(c, p["OT"][0] + 0.25, p["OT"][1] - 0.12)
        letter(c, (p["OT"][0] - 0.45, p["OT"][1] - 0.22), "H")
        bond(c, p["C"], p["OT"], 1, (0, CUT))
        bond(c, p["OT"], (p["OT"][0] - 0.45, p["OT"][1] - 0.22), 1, (CUT, 0.13))
        c.segment(_go(p["HN"], p["OS"], 0.16), _go(p["OS"], p["HN"], 0.3), color="mutedtext", width=1.4, dash="dotted")
    if arrows:
        for k, (a, b, by, start, stop) in enumerate(_arrows(p, state)):
            if k not in leave:
                bend(c, a, b, by, start=start, stop=stop)
    return p


def _go(p, q, d):
    """The point at the distance d from p on the way to q."""
    s = d / math.dist(p, q)
    return p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])


def _mid(p, q, t=0.5):
    return p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])


def _acid(c, x, y):
    """The second piece of the chain with its acid group, on its way out of the pocket."""
    m = (x + 1.25, y + 1.9)
    letter(c, (m[0] - 0.75, m[1] - 0.4), "R")
    bond(c, m, (m[0] - 0.75, m[1] - 0.4), 1, (0, 0.16))
    letter(c, (m[0], m[1] + 0.8), "O")
    bond(c, m, (m[0], m[1] + 0.8), 2, (0, CUT))
    o = (m[0] + 0.7, m[1] - 0.4)
    letter(c, o, "O", MINUS)
    c.label((o[0] + 0.2, o[1] + 0.14), "-", pos="center", color=MINUS)
    star(c, o[0] + 0.12, o[1] - 0.26)
    bond(c, m, o, 1, (0, CUT))
    bend(c, (m[0] - 0.1, m[1] - 0.4), (m[0] - 0.5, m[1] - 1.05), 0.08, colour="mutedtext", width=1.2)
    c.text((m[0] + 0.25, m[1] - 0.95), STRUT + "its H$^+$ is in the water now", pos="right", color="mutedtext", gap=0)


def _arrows(p, state):
    """The arrows that lead out of a state: (start, end, height, cut at the start, cut at the end). The first is always the one of the C=O."""
    c, o, s, n, w = p["C"], p["O"], p["OS"], p["NE"], p["OW"]
    if state in ("S0", "S3"):
        a, h = (s, p["HS"]) if state == "S0" else (w, p["HW"])
        out = [(_mid(c, o, 0.55), (o[0] - 0.08, o[1]), 0.34, 0.06, 0.14)]                                      # C=O to O
        if state == "S0":
            out += [((a[0] - 0.22, a[1]), c, 0.2, 0.0, 0.07)]
        else:
            out += [((a[0] - 0.13, a[1] + 0.18), c, -0.16, 0.0, 0.1)]
        out += [(_mid(a, h, 0.6), a, -0.3, 0.05, 0.16) if state == "S0" else (_mid(a, h, 0.65), (a[0] + 0.12, a[1] - 0.16), 0.2, 0.04, 0.0), ((n[0] - 0.2, n[1] - 0.07), h, 0.26 if state == "S0" else 0.24, 0.02, 0.16)]
        return out
    if state in ("S1", "S4"):
        back = ((o[0] - 0.24, o[1]), (c[0] - 0.09, c[1] + 0.45), -0.32, 0.02, 0.0)
        a = p["N"] if state == "S1" else s
        tip = (a[0] + 0.23, a[1]) if state == "S1" else (a[0] + 0.07, a[1] - 0.2)
        breaks = (_mid(c, a, 0.45), (a[0] + 0.1, a[1] + 0.18), 0.3, 0.04, 0.0) if state == "S1" else (_mid(c, a, 0.55), a, 0.3, 0.04, 0.17)
        return [back, breaks, (tip, p["HN"], 0.2 if state == "S1" else -0.2, 0.02, 0.16), (_mid(n, p["HN"], 0.55), n, -0.32, 0.03, 0.17)]
    return []


__all__ = ["AT", "CEILING", "FORTY", "GREY", "HOUR", "RT", "STAR", "YEAR", "bend", "beside", "bond", "frame", "graph", "height", "letter", "pair",
           "scene", "star", "way", "wedge"]
