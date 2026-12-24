"""Shared by the figures of A2, Chapter 10: the measured maps of linalool and vanillin as lines of equal height, computed maps
from a list of shifts, axes that are cut into pieces, the cards of linalool, and the threads of a map on a skeleton.

    a = Axis([(6.1, 4.9, 1.0, 6.0), (2.2, 1.1, 6.3, 11.0)])     a.at(5.12) gives the place in centimetres
    lines(c, "1138-hmbc", across, down, (20, 60, 200))          the measured map in the pieces of the two axes
    d = drawn(c, "linalool", 6.5, 4.0, 1.4)                      the skeleton with its middle at (6.5, 4.0)
    jump(c, d, 8, 7, "HMBC", 0.6)                                a thread of a map from atom 8 to atom 7
"""

import csv
import math
from functools import cache
from pathlib import Path

import numpy as np
from _a2 import CARBON, GREY, INFRARED, MAPS, MASS, OUT, PROTON, RIGHT, STRUT, WRONG, cross, hook, page, sign, strip, tint
from _a2_evidence import CORK, board, card, pin, stamp, suspect, thread

from chb.figlib import FULL, figure, molecules, spectra
from chb.figlib.geom import fmt

WIDE = 13.46
COSY, HSQC, HMBC = (MAPS[k][0] for k in ("COSY", "HSQC", "HMBC"))
DATA = Path(__file__).resolve().parents[2] / "data/A2/bmrb-maps/extract"
PROTONS = {"a": 5.91, "b": 5.22, "c": 5.12, "d": 5.07, "e": 2.03, "f": 1.69, "g": 1.61, "h": 1.57, "i": 1.28}
CARBONS = {"A": 145.00, "B": 132.01, "C": 124.28, "D": 111.70, "E": 73.51, "F": 42.00, "G": 27.89, "H": 25.72, "I": 22.79, "J": 17.71}
PLACE = {"A": 10, "B": 2, "C": 4, "D": 11, "E": 7, "F": 6, "G": 8, "H": 1, "I": 5, "J": 3}       # atoms of structures/linalool.yaml


class Axis:
    """An axis in one or more pieces, each as (shift at its start, shift at its end, place of the start, place of the end)."""

    def __init__(self, pieces):
        self.pieces = pieces

    def at(self, v):
        for a, b, p, q in self.pieces:
            if min(a, b) <= v <= max(a, b):
                return p + (v - a) / (b - a) * (q - p)
        return None


def rows(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


@cache
def grid(name):
    """The heights of a map as an array, with the shifts of its rows and columns. A point below the limit of the table is 0."""
    axis = next(r for r in rows("axes.csv") if r["map"] == name)
    cells = [(int(r["row"]), int(r["column"]), float(r["height"])) for r in rows(f"cells-{name}.csv")]
    i0, j0 = min(r[0] for r in cells) - 1, min(r[1] for r in cells) - 1
    z = np.zeros((max(r[0] for r in cells) - i0 + 2, max(r[1] for r in cells) - j0 + 2))
    for i, j, h in cells:
        z[i - i0, j - j0] = h
    down = float(axis["first_row_ppm"]) - float(axis["step_down_ppm"]) * (np.arange(z.shape[0]) + i0)
    across = float(axis["first_column_ppm"]) - float(axis["step_across_ppm"]) * (np.arange(z.shape[1]) + j0)
    return z, down, across


def contours(z, level):
    """The lines of the height `level` as lists of points (row, column), by the squares of the grid."""
    links = {}
    up = z >= level
    for i, j in np.argwhere((up[:-1, :-1].astype(int) + up[1:, :-1] + up[:-1, 1:] + up[1:, 1:]) % 4 != 0):
        cut = []
        for p, q in (((i, j), (i, j + 1)), ((i, j + 1), (i + 1, j + 1)), ((i + 1, j), (i + 1, j + 1)), ((i, j), (i + 1, j))):
            if up[p] != up[q]:
                cut.append((p, q))
        pairs = [cut] if len(cut) == 2 else [cut[:2], cut[2:]] if up[i, j] == (z[i:i + 2, j:j + 2].mean() >= level) else [[cut[0], cut[3]], [cut[1], cut[2]]]
        for a, b in pairs:
            links.setdefault(a, []).append(b)
            links.setdefault(b, []).append(a)
    out = []
    while links:
        at = next(iter(links))
        way = [at]
        while links.get(at):
            nxt = links[at].pop()
            links[nxt].remove(at)
            if not links[at]:
                del links[at]
            at = nxt
            way.append(at)
        links.pop(at, None)
        pts = []
        for p, q in way:
            t = (level - z[p]) / (z[q] - z[p])
            pts.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        out.append(pts)
    return [p for p in out if len(p) > 3]


def lines(c, name, across, down, levels, colour, width=0.6, keep=None):
    """The measured map in the pieces of the two axes, as lines of equal height. keep(across, down) may leave a line out."""
    z, rs, cs = grid(name)
    count = 0
    for a, b, p, q in across.pieces:
        for u, v, s, t in down.pieces:
            i = np.flatnonzero((rs >= min(u, v)) & (rs <= max(u, v)))
            j = np.flatnonzero((cs >= min(a, b)) & (cs <= max(a, b)))
            if not len(i) or not len(j):
                continue
            part = np.zeros((len(i) + 2, len(j) + 2))
            part[1:-1, 1:-1] = z[i[0]:i[-1] + 1, j[0]:j[-1] + 1]
            for level in levels:
                for way in contours(part, level):
                    pts = []
                    for y, x in way:
                        h = min(max(cs[j[0]] + (x - 1) * (cs[1] - cs[0]), min(a, b)), max(a, b))
                        k = min(max(rs[i[0]] + (y - 1) * (rs[1] - rs[0]), min(u, v)), max(u, v))
                        pts.append((h, k))
                    mid = np.mean(pts, axis=0)
                    if keep and not keep(*mid):
                        continue
                    count += 1
                    c.path([(p + (h - a) / (b - a) * (q - p), s + (k - u) / (v - u) * (t - s)) for h, k in pts], color=colour, width=width)
    return count


def frame(c, across, down, xticks=(), yticks=(), xaxis="across: proton, down: carbon, shifts in ppm", yaxis="", side="right", foot=0.95, back="white"):
    """The boxes of a map with its numbers: across below, down at the right."""
    for _, _, p, q in across.pieces:
        for _, _, s, t in down.pieces:
            c.polygon([(p, s), (q, s), (q, t), (p, t)], color="ink", width=0.6, fill=back)
    low = min(min(s, t) for *_, s, t in down.pieces)
    left, right = min(p for *_, p, _ in across.pieces), max(q for *_, q in across.pieces)
    for t in xticks:
        c.tick((across.at(t), low), (0, 1), length=5)
        c.label((across.at(t), low), fmt(t), pos="below", size="footnotesize", gap=3.4, tick=True)
    edge = right if side == "right" else left
    for t in yticks:
        c.tick((edge, down.at(t)), (1, 0), length=5)
        c.label((edge, down.at(t)), fmt(t), pos=side, size="footnotesize", gap=3.4, tick=True)
    if xaxis:
        c.text(((left + right) / 2, low - foot), STRUT + xaxis)
    if yaxis:
        top = max(max(s, t) for *_, s, t in down.pieces)
        c.text((right + 0.75, top + 0.32), STRUT + yaxis, pos="left", gap=0)


def spread(places, least):
    """The places in their order, moved apart so that two neighbours are at least `least` apart."""
    order = sorted(range(len(places)), key=lambda k: places[k])
    v = [places[k] for k in order]
    for _ in range(200):
        for k in range(len(v) - 1):
            d = least - (v[k + 1] - v[k])
            if d > 1e-6:
                v[k] -= d / 2
                v[k + 1] += d / 2
    out = [0.0] * len(places)
    for k, y in zip(order, v, strict=True):
        out[k] = y
    return out


def carbon_side(c, down, x, shifts, colour=CARBON, long=0.35, least=0.36, bare=()):
    """The carbon lines at the left of a map, turned by a quarter, with their letters. bare are letters without a spot."""
    names = list(shifts)
    ys = [down.at(shifts[n]) for n in names]
    for n, y, up in zip(names, ys, spread(ys, least), strict=True):
        c.segment((x, y), (x - long, y), color=colour, width=1.6)
        c.segment((x - long, y), (x - long - 0.15, up), color=GREY, width=0.4)
        c.text((x - long - 0.33, up), STRUT + n, color=colour)


def trace(c, across, base, high, tops, letters=None, turned=False, least=0.27, gap=0.24):
    """The measured proton spectrum of linalool along the pieces of an axis. tops are the heights that reach the top of each piece;
    a taller line is cut there. turned lays it down the left side, from the line at `base` to the left."""
    data = [(float(r["shift_ppm"]), float(r["height"])) for r in rows("trace-1138.csv")]
    for (a, b, p, q), top in zip(across.pieces, tops, strict=True):
        pts = [(p + (v - a) / (b - a) * (q - p), min(h / top, 1.0) * high) for v, h in data if min(a, b) <= v <= max(a, b)]
        c.path([(base - h, x) if turned else (x, base + h) for x, h in thin(pts)], color=PROTON, width=0.8)
        if letters:
            names = [n for n, v in letters.items() if min(a, b) <= v <= max(a, b)]
            xs = [across.at(letters[n]) for n in names]
            for n, x, z in zip(names, xs, spread(xs, least), strict=True):
                c.text((base - high - gap, z) if turned else (z, base + high + gap), STRUT + n, color=PROTON)


def thin(pts, least=0.006):
    """The points of a curve without those that the eye cannot see: a point stays if the curve without it moves by more than `least`."""
    keep, todo = {0, len(pts) - 1}, [(0, len(pts) - 1)]
    p = np.asarray(pts, float)
    while todo:
        i, j = todo.pop()
        if j - i < 2:
            continue
        part = p[i + 1:j]
        line = p[i, 1] + (p[j, 1] - p[i, 1]) * (part[:, 0] - p[i, 0]) / ((p[j, 0] - p[i, 0]) or 1)
        far = np.abs(part[:, 1] - line)
        k = int(far.argmax())
        if far[k] > least:
            keep.add(i + 1 + k)
            todo += [(i, i + 1 + k), (i + 1 + k, j)]
    return [pts[k] for k in sorted(keep)]


def comb(c, across, base, high, signals, letters="", turned=False, mhz=500.0, width=2.0, gap=0.24, top=0.8):
    """A computed proton spectrum along an axis. signals are figlib Signal; the letters go with their order. Lines above `top` of
    the tallest are not cut, small signals are drawn by their own height."""
    f = spectra.nmr(signals, mhz, width)
    for a, b, p, q in across.pieces:
        x, y = spectra.sample(f, max(a, b), min(a, b))
        most = max(y.max(), 1e-9)
        pts = [(p + (u - a) / (b - a) * (q - p), v / most * high * top) for u, v in zip(x, y, strict=True)]
        c.path([(base - h, u) if turned else (u, base + h) for u, h in thin(pts)], color=PROTON, width=0.9)
    for n, s in zip(letters.strip(), signals, strict=False):
        x = across.at(s.shift)
        c.text((base - high - gap, x) if turned else (x, base + high + gap), STRUT + n, color=PROTON)


def spots(c, across, down, pairs, colour, r=0.12, ring=False):
    for a, b in pairs:
        c.circle((across.at(a), down.at(b)), r, n=40, color=colour, fill="white" if ring else colour, width=1.2)


def computed_cosy(c, box, signals, letters, pairs, lo, hi, ticks, side=0.9, r=0.12, xaxis="shift of the proton in ppm", walk=()):
    """A COSY map from a list of signals: the spectrum on two sides, the diagonal, and two spots for each pair of letters. box is
    (x0, x1, y0, y1) of the square; blank letters are not written, and the pairs then name the signals 0, 1, 2; hi the shift at the left and at the bottom. Gives the two axes."""
    x0, x1, y0, y1 = box
    across, down = Axis([(hi, lo, x0, x1)]), Axis([(lo, hi, y1, y0)])
    frame(c, across, down, ticks, ticks, xaxis, "")
    c.segment((x0, y0), (x1, y1), color=GREY, width=0.5, dash="dashed")
    comb(c, across, y1 + 0.06, side, signals, letters)
    comb(c, down, x0 - 0.06, side, signals, letters, turned=True)
    at = {n: s.shift for n, s in zip(letters if letters.strip() else "0123456789", signals, strict=False)}
    for a, b in walk:
        p, q = at[a], at[b]
        c.path([(across.at(p), down.at(p)), (across.at(p), down.at(q)), (across.at(q), down.at(q))], color=WRONG, width=1.2)
    spots(c, across, down, [(v, v) for v in at.values()], COSY, r, ring=True)
    spots(c, across, down, [(at[p], at[q]) for a, b in pairs for p, q in ((a, b), (b, a))], COSY, r)
    return across, down


def record(name):
    return molecules.structure(f"structures/{name}.yaml")


def drawn(c, name, x, y, bond, h=(), color=None, turn=None, letters=(), highlight=()):
    """The skeleton of a record with the middle of its atoms at (x, y)."""
    mol = record(name)
    xy = np.asarray(mol.xy, float)
    mid = (xy.min(axis=0) + xy.max(axis=0)) / 2
    return molecules.skeletal(c, mol, at=tuple(np.array([x, y]) + bond * (xy[0] - mid)), bond=bond, h=h, color=color, letters=letters, highlight=highlight)


def tag(c, d, n, words, angle, gap=0.36, colour=CARBON, **kw):
    """Words beside atom n of a drawing, at an angle in degrees."""
    k = math.radians(angle)
    x, y = d.atom(n)
    c.text((x + gap * math.cos(k), y + gap * math.sin(k)), STRUT + words, color=colour, **kw)


def bend(p, q, up, short=(0.0, 0.0), n=40):
    """A curve from p to q that goes to the left of the way by `up` centimetres, cut by short at its two ends."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    far = math.hypot(*d)
    normal = np.array([-d[1], d[0]]) / far
    m = (p + q) / 2 + 2 * up * normal
    t = np.linspace(0, 1, 160)[:, None]
    pts = (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t ** 2 * q
    keep = (np.hypot(*(pts - p).T) >= short[0]) & (np.hypot(*(pts - q).T) >= short[1])
    pts = pts[keep]
    return pts[np.linspace(0, len(pts) - 1, n).astype(int)]


def jump(c, d, a, b, kind, up, short=(0.18, 0.18), width=1.5, both=False, colour=None):
    """A thread of a map between two atoms of a drawing: COSY solid, HMBC dashed, with a tip at the end."""
    ink, dash = MAPS[kind]
    way = bend(d.atom(a) if isinstance(a, int) else a, d.atom(b) if isinstance(b, int) else b, up, short)
    c.path(way, color=colour or ink, width=width, dash=dash, arrow="<->" if both else "->")
    return way[len(way) // 2]


def piece(c, x, y, w, h, words, under="", ends=(), out=False, number=None):
    """A card with a piece of a molecule and a ring at its edge for each free end; ends are "left" and "right"."""
    card(c, x, y, w, h, colour=GREY, out=out, number=number)
    c.text((x, y + (0.2 if under else 0)), STRUT + words, size="large")
    if under:
        c.text((x, y - 0.36), STRUT + under, color=CARBON)
    at = {}
    for e in ends:
        s = -1 if e == "left" else 1
        at[e] = (x + s * w / 2, y)
        c.circle(at[e], 0.11, n=40, color=WRONG, fill="white", width=1.4)
    return at


CARDS = ((r"CH$_2$=CH", "D, A", ("right",)), (r"C(CH$_3$)(OH)", "E, G", ("left", "right")), (r"CH$_2$-CH$_2$", "F, I", ("left", "right")),
         (r"CH=C(CH$_3$)$_2$", "C, B, H, J", ("left",)))
Signal = spectra.Signal

__all__ = ["Axis", "CARBON", "CARBONS", "CARDS", "CORK", "COSY", "FULL", "GREY", "HMBC", "HSQC", "INFRARED", "MAPS", "MASS", "OUT", "PLACE", "PROTON",
           "PROTONS", "RIGHT", "STRUT", "Signal", "WIDE", "WRONG", "bend", "board", "carbon_side", "card", "comb", "computed_cosy", "contours", "cross",
           "drawn", "figure", "fmt", "frame", "grid", "hook", "jump", "lines", "math", "molecules", "np", "page", "piece", "pin", "record", "rows", "sign",
           "spots", "spread", "stamp", "strip", "suspect", "tag", "thread", "tint", "trace"]
