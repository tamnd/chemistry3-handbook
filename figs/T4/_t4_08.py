r"""Shared by the figures of T4, Chapter 8: the crystal of apatite, heaps and fields, bands whose width is a mass, and the numbers of the chapter.

    heap(c, 5.0, 11.0, 1.2, 2.2)                             # a heap of gypsum on the ground at y = 1.2, 2.2 cm high
    apatite(c, 3.0, 2.5, 0.42, turn=20, tilt=16)             # one box of the crystal, 0.42 cm for 0.1 nm
    band(c, (2, 5), (6, 4), 0.6, GYPSUM_INK)                 # a stream that is 0.6 cm wide

What a figure tells about a real place has a source in its caption. A heap is a drawing and never a plan.
"""

import csv
import math
import os

from _t4 import BACK, ENERGY, FILL, GONE, GREY, LINE, MAIN, MARK, MASS, RIGHT, ROUND, STRUT, WRONG, arrow, cross, dot, dotted_box, hook, page, says, stream, tint, tonne, unit, words
from _t4_07 import band, bars, chem, graph, house, panel, tree, water, works
from _t4_numbers import molar

ROCK_INK, ACID_INK, GYPSUM_INK, PHOSPHATE_INK, POTASH_INK, SALT_INK, IRON_INK, TITAN_INK, CHLORINE_INK = (
    "#7C5A2E", "#B4452C", "#64748B", "#B45309", "#7C3AED", "#2563A8", "#15803D", "#0E7490", "#4D7C0F")
CALCIUM, OXYGEN, FLUORIDE = "#C084CF", "#F3E3CF", "#5CB377"                                      # the balls of the crystal, as in E1 Chapter 3

# ------------------------------------------------------------------------------------------ the numbers of the chapter
APATITE, GYPSUM, ACID, OXIDE, SULFURIC = molar("Ca5P3O12F"), molar("CaSO6H4"), molar("H3PO4"), molar("P2O5"), molar("H2SO4")
WET = {"rock": 1.0, "sulfuric acid": 5 * SULFURIC / APATITE, "water": 10 * molar("H2O") / APATITE,
       "phosphoric acid": 3 * ACID / APATITE, "gypsum": 5 * GYPSUM / APATITE, "hydrogen fluoride": molar("HF") / APATITE}    # tonnes for one tonne of apatite
assert [round(x, 2) for x in WET.values()] == [1.0, 0.97, 0.36, 0.58, 1.71, 0.04]
assert round(5 * GYPSUM / (3 * ACID), 2) == 2.93 and round(5 * GYPSUM / (1.5 * OXIDE), 2) == 4.04
SALT_OF_PHOSPHATE, SULFATE = molar("CaH6P2O9"), molar("CaSO4")
SINGLE = 3 * OXIDE / (3 * SALT_OF_PHOSPHATE + 7 * SULFATE)
TRIPLE = OXIDE / SALT_OF_PHOSPHATE
assert round(100 * SINGLE, 1) == 24.9 and round(100 * TRIPLE, 1) == 56.3
P_IN_OXIDE, K_IN_OXIDE = 2 * molar("P") / OXIDE, 2 * molar("K") / molar("K2O")
assert round(P_IN_OXIDE, 3) == 0.436 and round(K_IN_OXIDE, 3) == 0.830
WHITE = {"ilmenite": molar("FeTiO3") / molar("TiO2"), "sulfuric acid": 2 * SULFURIC / molar("TiO2"), "iron salt": molar("FeSO11H14") / molar("TiO2"),
         "thin acid": SULFURIC / molar("TiO2"), "water": 6 * molar("H2O") / molar("TiO2"), "chlorine": 2 * molar("Cl2") / molar("TiO2"),
         "carbon": molar("C") / molar("TiO2"), "carbon dioxide": molar("CO2") / molar("TiO2"), "oxygen": molar("O2") / molar("TiO2"), "tetrachloride": molar("TiCl4") / molar("TiO2")}
assert [round(WHITE[k], 2) for k in ("ilmenite", "sulfuric acid", "iron salt", "thin acid", "chlorine")] == [1.90, 2.46, 3.48, 1.23, 1.78]
INDEX = {"binder": 1.50, "rutile": 2.609, "zinc oxide": 2.02}                                    # refractive indices [@wikipediatitaniumdioxide2026; @wikipediazincoxide2026]


def one_face(n1, n2=INDEX["binder"]):
    """The share of light that turns back at one face, for light that falls straight on it."""
    return ((n1 - n2) / (n1 + n2)) ** 2


assert round(100 * one_face(INDEX["rutile"]), 1) == 7.3 and round(100 * one_face(INDEX["zinc oxide"]), 1) == 2.2


def data(*path):
    """The rows of a CSV file below data/, without its comment lines."""
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data")
    with open(os.path.join(root, *path), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))

SHEETS = {int(r["sheet"]): (int(r["year"]), float(r["production_kt"]) / 1000, float(r["reserves_kt"]) / 1000) for r in data("I1", "group-15", "extract", "phosphate-world.csv")}   # million tonnes
END = {k: v[0] + v[2] / v[1] for k, v in SHEETS.items()}                                         # the "last year of rock" of each sheet
assert [round(END[k]) for k in (2000, 2010, 2011, 2025)] == [2086, 2110, 2379, 2332]


# ------------------------------------------------------------------------------------------ the crystal
EDGE, HIGH = 9.3874, 6.8920                                                                      # one box of fluorapatite in 0.1 nm [@fleet1997]
SITES = {"Ca1": (0.66667, 0.33333, 0.0), "Ca2": (0.99103, 0.24124, 0.25), "P": (0.36863, 0.39783, 0.25), "F": (0.0, 0.0, 0.25),
         "O1": (0.4845, 0.3257, 0.25), "O2": (0.4665, 0.5865, 0.25), "O3": (0.2563, 0.3408, 0.0713)}


def orbit(p):
    """All places of one kind in a box, by the symmetry P 63/m."""
    x, y, z = p
    half = [(x, y, z), (-y, x - y, z), (-x + y, -x, z), (-x, -y, z + 0.5), (y, -x + y, z + 0.5), (x - y, x, z + 0.5)]
    out = []
    for q in half + [tuple(-u for u in q) for q in half]:
        q = tuple(0.0 if u % 1 > 0.9995 else u % 1 for u in q)
        if not any(all(min(abs(a - b), 1 - abs(a - b)) < 0.002 for a, b in zip(q, o)) for o in out):
            out.append(q)
    return out


def there(q):
    """A place of the box in 0.1 nm: to the right, upwards, to the back."""
    return EDGE * (q[0] - q[1] / 2), HIGH * q[2], EDGE * q[1] * math.sqrt(3) / 2


CORNERS = ((0, 0), (1, 0), (1, 1), (0, 1))


def box_of_ions():
    """What one draws of a box: a list of (kind, place), and for each phosphate the places of its four oxygen atoms."""
    ions = [("Ca", (q[0], q[1], z)) for q in orbit(SITES["Ca1"]) for z in ((q[2],) if q[2] > 0.1 else (0.0, 1.0))]
    ions += [("Ca", q) for q in orbit(SITES["Ca2"])]
    ions += [("F", (x, y, z)) for x, y in CORNERS for z in (0.25, 0.75)]
    oxygen = [tuple(u + d for u, d in zip(q, (i, j, k))) for s in ("O1", "O2", "O3") for q in orbit(SITES[s]) for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)]
    groups = [(q, [o for o in oxygen if math.dist(there(o), there(q)) < 1.7]) for q in orbit(SITES["P"])]
    return ions, groups


_ions, _groups = box_of_ions()
assert len(orbit(SITES["Ca1"])) + len(orbit(SITES["Ca2"])) == 10 and len(_groups) == 6 and all(len(o) == 4 for _, o in _groups) and len(orbit(SITES["F"])) == 2


def apatite(c, x, y, s, turn=20, tilt=16, show=("Ca", "P", "F")):
    """One box of the crystal with its middle at (x, y), s centimetres for 0.1 nm. show names what is drawn."""
    ions, groups = box_of_ions()
    mid = there((0.5, 0.5, 0.5))
    a, b = math.radians(turn), math.radians(tilt)

    def at(q):
        u, v, w = (i - j for i, j in zip(there(q), mid))
        u, w = u * math.cos(a) - w * math.sin(a), u * math.sin(a) + w * math.cos(a)
        v, w = v * math.cos(b) + w * math.sin(b), -v * math.sin(b) + w * math.cos(b)
        k = 1 / (1 + 0.018 * w)
        return x + s * k * u, y + s * k * v, w, k

    things = []

    def stick(p, q, ink, wide):
        things.append(((p[2] + q[2]) / 2 + 0.01, lambda: c.segment(p[:2], q[:2], color=ink, width=wide, layer=MAIN)))

    def ball(q, r, fill):
        p = at(q)
        things.append((p[2], lambda: c.circle(p[:2], s * p[3] * r, fill=fill, color="ink", width=0.5, layer=MAIN)))
        return p

    for i in range(4):
        p, q = CORNERS[i], CORNERS[(i + 1) % 4]
        for e in ((p + (0,), p + (1,)), (p + (0,), q + (0,)), (p + (1,), q + (1,))):
            stick(at(e[0]), at(e[1]), GREY, 0.8)
    for kind, q in ions:
        if kind in show:
            ball(q, 0.62 if kind == "F" else 0.52, FLUORIDE if kind == "F" else CALCIUM)
    if "P" in show:
        for q, four in groups:
            p = ball(q, 0.38, PHOSPHATE_INK)
            for o in four:
                stick(p, ball(o, 0.38, OXYGEN), PHOSPHATE_INK, 1.4)
    for _, draw in sorted(things, key=lambda t: -t[0]):
        draw()


# ------------------------------------------------------------------------------------------ drawing
def heap(c, x0, x1, y, high, slope=0.9, ink=GYPSUM_INK, k=0.88, pond=False):
    """A heap from the side: flat on top and steep at its sides."""
    d = slope * high
    c.polygon([(x0, y), (x0 + d, y + high), (x1 - d, y + high), (x1, y)], fill=tint(ink, k), color=ink, width=1.0)
    for i in (1, 2):
        t = i / 3
        c.segment((x0 + d * t, y + high * t), (x1 - d * t, y + high * t), color=tint(ink, 0.55), width=0.6)
    if pond:
        water(c, x0 + d + 0.35, y + high - 0.16, x1 - d - 0.35, y + high)


def wheat(c, x, y, h, ink="#A16207"):
    """One plant of wheat."""
    c.path([(x, y), (x + 0.04 * h, y + h)], color="#4D7C0F", width=0.9)
    for i in range(4):
        for d in (-1, 1):
            p = (x + 0.04 * h, y + h * (0.72 + 0.09 * i))
            c.segment(p, (p[0] + d * 0.08, p[1] + 0.1), color=ink, width=1.3)


def bag(c, x, y, w, h, lines=(), ink=GREY, k=0.93, title=""):
    """A bag that stands on y with its middle at x, with a label."""
    c.path([(x - w / 2, y), (x - w / 2 - 0.05, y + 0.5 * h), (x - w / 2 + 0.05, y + h), (x + w / 2 - 0.05, y + h), (x + w / 2 + 0.05, y + 0.5 * h), (x + w / 2, y), (x - w / 2, y)], color=ink, width=1.2, fill=tint(ink, k))
    c.segment((x - w / 2 + 0.05, y + h - 0.16), (x + w / 2 - 0.05, y + h - 0.16), color=ink, width=0.8, dash="dashed")
    if title:
        words(c, x, y + h - 0.45, title, colour=ink)
    for i, line in enumerate(lines):
        words(c, x, y + h - 0.95 - 0.42 * i, line)


def ground(c, x0, x1, y, ink="#7C5A2E"):
    c.segment((x0, y), (x1, y), color=ink, width=1.4)


__all__ = ["ACID", "ACID_INK", "APATITE", "BACK", "CALCIUM", "CHLORINE_INK", "CORNERS", "EDGE", "END", "ENERGY", "FILL", "FLUORIDE", "GONE", "GREY", "GYPSUM", "GYPSUM_INK", "HIGH", "INDEX", "IRON_INK", "K_IN_OXIDE",
           "LINE", "MAIN", "MARK", "MASS", "OXIDE", "OXYGEN", "PHOSPHATE_INK", "POTASH_INK", "P_IN_OXIDE", "RIGHT", "ROCK_INK", "ROUND", "SALT_INK", "SALT_OF_PHOSPHATE", "SHEETS", "SINGLE", "SITES", "STRUT", "SULFATE",
           "TITAN_INK", "TRIPLE", "WET", "WHITE", "WRONG", "apatite", "arrow", "bag", "band", "bars", "box_of_ions", "chem", "cross", "data", "dot", "dotted_box", "graph", "ground", "heap", "hook", "house", "math", "molar",
           "one_face", "orbit", "page", "panel", "says", "stream", "there", "tint", "tonne", "tree", "unit", "water", "wheat", "words", "works"]
