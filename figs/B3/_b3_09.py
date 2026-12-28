"""The ribosome as the figures of B3 Chapter 9 draw it. The canvas is in centimetres (_b3.page).

    ribosome(c, 6.0, 2.5)                        the two halves; (x, y) is the middle of the word in place P, at the height of the message
    place(x, "A")                                the x of a place
    message(c, 6.0, 2.5, "GCCCUGUGG", 3)         a message whose letter number 3 is the first one in place P
    trna(c, 6.0, 2.5, "P", "CUG")                a transfer RNA in a place, with the partner of this word; gives the place of its load
    trna(c, 6.0, 2.5, "A", "UGG", s=0.5, ink=B)  a small one without letters
    chain(c, x, y, "MAL")                        a chain that stands upright on (x, y); its last amino acid is the lowest one
    PLACES["A"], COPIES["large"]                 the places of the entry 4Y4P, from data/B3/three-places
    SHELLS, NEAREST                              who stands near the new bond
"""

import csv
import math
from pathlib import Path

from _b3 import EDGE, GREY, PROTEIN, RNA, tint
from _b3_01 import words
from _b3_08 import CODE, SHORT, bead
from _b3_strand import FILL, SIGN, partner

DATA = Path(__file__).resolve().parents[2] / "data" / "B3" / "three-places" / "extract"
LARGE, SMALL = "#7C3AED", "#B45309"                       # the two halves
ONE, TWO, THREE = "#1D4ED8", "#C2410C", "#0F6868"         # three transfer RNAs that must be told apart
STEP = 0.42                                               # one letter of the message
SHIFT = {"E": -3 * STEP, "P": 0.0, "A": 3 * STEP}


def _rows(name):
    with open(DATA / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


PLACES = {}
for _r in _rows("places"):
    PLACES.setdefault(_r["part"], {})[int(_r["number"]), _r["atom"]] = tuple(float(_r[a + "_A"]) for a in "xyz")
SHELLS = [(int(r["from_A"]), int(r["rna_atoms"]), int(r["protein_atoms"])) for r in _rows("shells")]
NEAREST = [(r["protein"], float(r["nearest_atom_A"])) for r in _rows("nearest-proteins")]


def smooth(points, n=8):
    """A closed smooth line through the points."""
    out, m = [], len(points)
    for k in range(m):
        a, b, g, d = (points[(k + j) % m] for j in (-1, 0, 1, 2))
        for i in range(n):
            t = i / n
            out.append(tuple(0.5 * (2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - s) * t * t + (3 * q - p - 3 * r + s) * t**3) for p, q, r, s in zip(a, b, g, d, strict=True)))
    return out


UPPER = [(-2.35, 0.98), (-2.75, 1.7), (-2.6, 2.9), (-1.75, 3.95), (0.0, 4.4), (1.75, 3.95), (2.6, 2.9), (2.75, 1.7), (2.35, 0.98), (0.0, 0.92)]
LOWER = [(-2.35, 0.74), (-2.75, 0.1), (-2.2, -0.75), (0.0, -1.05), (2.2, -0.75), (2.75, 0.1), (2.35, 0.74), (0.0, 0.8)]


def ribosome(c, x, y, s=1.0, upper=True, lower=True, pale=0.86):
    for on, form, ink in ((lower, LOWER, SMALL), (upper, UPPER, LARGE)):
        if on:
            c.polygon([(x + s * a, y + s * b) for a, b in smooth(form)], fill=tint(ink, pale), color=tint(ink, 0.35), width=1.2)


def place(x, name, s=1.0):
    return x + s * SHIFT[name]


def field(c, x, y, a, w, h, faded=False):
    c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], fill=tint(FILL[a], 0.8 if faded else 0.35), color="white", width=0.7)
    words(c, x, y, a)


def message(c, x, y, letters, first=0, frames=True, faded=()):
    """The message as fields with letters. The letter number first is the first one of the word in place P."""
    at = [x + (k - first - 1) * STEP for k in range(len(letters))]
    c.segment((at[0] - 0.32, y - 0.24), (at[-1] + 0.32, y - 0.24), color=RNA, width=2.2)
    for k, a in enumerate(letters):
        field(c, at[k], y, a, STEP, 0.46, k in faded)
    for k in range(first % 3, len(letters) - 2, 3):
        if frames:
            c.path([(at[k] - 0.17, y - 0.3), (at[k] - 0.17, y - 0.4), (at[k + 2] + 0.17, y - 0.4), (at[k + 2] + 0.17, y - 0.3)], color=EDGE, width=0.9)
    return at


TIP = {"E": (-0.3, 2.75), "P": (0.36, 2.82), "A": (-0.36, 2.82)}         # the loaded ends of P and A lean to each other


def trna(c, x, y, where, word=None, s=1.0, ink=RNA, anticodon=None, tip=None, shift=0.0):
    """A transfer RNA that stands in a place; word is the word below it. Gives its loaded end."""
    u = place(x, where, s) + shift
    a, b = tip or TIP[where]
    foot, end = y + 0.76 * s, (u + a * s, y + b * s)
    way = [(u, foot), (u, y + 1.75 * s), (u + 0.16 * a * s, y + 2.05 * s), (u + 0.75 * a * s, y + 2.45 * s)]
    c.path(way, color=ink, width=10.5 * s)
    c.path(way, color=tint(ink, 0.8), width=7.6 * s)
    for k in range(4):
        v = y + (1.0 + 0.24 * k) * s
        c.segment((u - 0.12 * s, v), (u + 0.12 * s, v), color=tint(ink, 0.35), width=0.9)
    c.segment(way[-1], end, color=ink, width=1.6)
    if word or anticodon:
        letters = anticodon or partner(word, rna=True)
        c.segment((u - 1.42 * STEP, foot), (u + 1.42 * STEP, foot), color=ink, width=2.2)
        for k, q in enumerate(letters):
            v = u + (k - 1) * STEP
            c.polygon([(v - 0.18, foot), (v + 0.18, foot), (v + 0.18, foot - 0.44), (v - 0.18, foot - 0.44)], fill=FILL[q], color="white", width=0.6)
            words(c, v, foot - 0.22, q, colour=SIGN[q])
    else:
        c.segment((u - 0.5 * s, foot), (u + 0.5 * s, foot), color=ink, width=2.0)
        for k in (-1, 0, 1):
            c.segment((u + 0.4 * k * s, foot), (u + 0.4 * k * s, foot - 0.4 * s), color=ink, width=2.0)
    return end


def chain(c, x, y, aminos, step=0.6, r=0.27, lean=0.0):
    """A chain that stands upright; its last amino acid is at (x, y), and the first one, M, is the highest."""
    at = [(x + lean * math.sin(1.1 * k), y + step * k) for k in range(len(aminos))]
    c.path(at, color=EDGE, width=1.4)
    for p, a in zip(at, reversed(aminos), strict=True):
        bead(c, *p, a, r)
    return at


def balls(c, x, y, n, inks, step=0.26, r=0.12, lean=0.05):
    """A chain without names, for small pictures; inks has the colour of each ball from the lowest one."""
    at = [(x + lean * (1 if k % 2 else -1), y + step * k) for k in range(n)]
    c.path(at, color=EDGE, width=1.0)
    for p, ink in zip(at, inks, strict=True):
        c.circle(p, r, fill=tint(ink, 0.35), color=ink, width=0.8)
    return at


def ribbon(c, places, x, y, scale, ink, width=4.5, steps=4, parts=None):
    """The pieces of a smooth band through places in space, for paint(); with parts=None they are drawn at once."""
    got, n = [], len(places)
    for k in range(n - 1):
        a, b, g, d = (places[min(max(k + j, 0), n - 1)] for j in (-1, 0, 1, 2))
        pts = []
        for i in range(steps + 1):
            t = i / steps
            pts.append(tuple(0.5 * (2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - s) * t * t + (3 * q - p - 3 * r + s) * t**3) for p, q, r, s in zip(a, b, g, d, strict=True)))
        got += [((u[2] + v[2]) / 2, u, v, ink, width) for u, v in zip(pts, pts[1:], strict=False)]
    if parts is None:
        paint(c, got, x, y, scale)
    else:
        parts += got


def paint(c, parts, x, y, scale):
    for _, u, v, ink, width in sorted(parts, key=lambda q: q[0]):
        p, q = copy_xy(u, x, y, scale), copy_xy(v, x, y, scale)
        far = math.dist(p, q) or 1.0
        e = (0.025 * (q[0] - p[0]) / far, 0.025 * (q[1] - p[1]) / far)
        c.segment(p, q, color="white", width=width + 1.8)
        c.segment((p[0] - 2 * e[0], p[1] - 2 * e[1]), (q[0] + 2 * e[0], q[1] + 2 * e[1]), color=ink, width=width)


INKS = {"E": "#6B7280", "P": ONE, "A": TWO}


def small(c, x, y, s, standing, blocks, first=-1, chains=(), helper=None, pale=0.9):
    """A small ribosome without letters. standing is {"P": ink, ...} or {"A": (ink, shift, tip)}; blocks are the colours of the
    words of the message, and first the place of the first one, counted in words from place P. chains is [(place, inks)]."""
    ribosome(c, x, y, s, pale=pale)
    for k, ink in enumerate(blocks):
        u = x + (first + k) * 3 * STEP * s
        c.polygon([(u - 0.6 * s, y - 0.2 * s), (u + 0.6 * s, y - 0.2 * s), (u + 0.6 * s, y + 0.24 * s), (u - 0.6 * s, y + 0.24 * s)], fill=tint(ink, 0.45), color=ink, width=0.8)
    ends = {}
    for where, what in standing.items():
        ink, shift, tip = what if isinstance(what, tuple) else (what, 0.0, None)
        ends[where] = trna(c, x, y, where, None, s, ink, tip=tip, shift=shift)
    for where, inks in chains:
        p = ends[where]
        balls(c, p[0], p[1] + 0.18 * s, len(inks), inks, 0.38 * s, 0.17 * s, 0.04 * s)
    return ends


def says(word):
    return SHORT[CODE[word]]


def copy_xy(p, x, y, s):
    return x + s * p[0], y + s * p[1]


__all__ = ["DATA", "LARGE", "NEAREST", "ONE", "PLACES", "PROTEIN", "SHELLS", "SMALL", "STEP", "THREE", "TWO", "GREY", "INKS", "balls", "chain", "copy_xy", "message", "paint", "place", "ribbon", "ribosome", "says", "small", "smooth", "trna"]


RIGHTS, WRONGS = "#15803D", "#BE123C"                     # right and nearly right partners in the figures of the two tests


def crowd(c, x, y, many, ink, step=0.17, r=0.065):
    """A square of 100 places with its upper left corner at (x, y); so many of them hold a ball."""
    for k in range(100):
        p = (x + (k % 10 + 0.5) * step, y - (k // 10 + 0.5) * step)
        c.circle(p, r if k < many else 0.02, fill=ink if k < many else tint(EDGE, 0.6), color=None)


def room(c, x, y, w, h, title, ink=EDGE):
    """A place where a partner waits; (x, y) is the lower left corner."""
    c.rounded_rect(x, y, x + w, y + h, 0.12, fill=tint(ink, 0.94), color=tint(ink, 0.3), width=1.0)
    words(c, x + w / 2, y + h - 0.32, title)
