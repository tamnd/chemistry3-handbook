"""The shared numbers and shapes of the figures of T4, Chapter 2 (feedstocks and the product tree). The numbers of the text come from here as well.

A tree lies on its side: the trunk is on the left, and a branch is as thick as the tonnes that go into it. What a product weighs in the end is
another number, because chlorine, oxygen or water may have joined on the way. So each branch counts the trunk's substance only.
"""

import csv
import math
from pathlib import Path

from _t4 import BACK, ENERGY, FILL, GONE, GREY, LINE, MARK, MASS, RIGHT, WRONG, arrow, cross, dotted_box, hook, page, says, tint, unit, words
from _t4_numbers import TONNE, molar

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

__all__ = ["ACETONE", "AMMONIA97", "BACK", "CARBON", "CRACKER", "ENERGY", "ETHENE97", "FILL", "FOAM", "FULL", "GLYCOL", "GONE", "GREY", "LINE", "MARK", "MASS", "NEEDS", "PROPENE97", "PVC", "RAW", "RIGHT", "STYRENE",
           "WORLD20", "WRONG", "arrow", "ball", "band", "bottle", "box", "burst", "can", "carbon_part", "cross", "dotted_box", "figure", "graph", "hook", "loaf", "page", "price", "rect",
           "salt", "says", "shirt", "size_cost", "split", "spoon", "tank", "tint", "tree", "truck", "tumbler", "unit", "words", "years"]

LB = 0.45359237                                                      # million tonnes in one billion pounds
HERE = Path(__file__).resolve().parents[2]


# ------------------------------------------------------------------------------------------ the rule of 0.6
def size_cost(size, power=0.6):
    """The cost of a plant against that of the plant with the size 1 (T1, eq:cos-size)."""
    return size ** power


assert round(size_cost(2), 2) == 1.52 and round(size_cost(2) / 2, 2) == 0.76 and round(size_cost(10) / 10, 2) == 0.40 and round(size_cost(0.5) / 0.5, 2) == 1.32


# ------------------------------------------------------------------------------------------ the seven carriers of the world in 2020, from meng2023
ALKENES, RINGS, ALL = 290, 116, 693                                 # million tonnes: with butadiene, and without the ethene from methanol twice
WORLD20 = {"ammonia": 185, "ethene": 0.56 * ALKENES, "propene": 0.39 * ALKENES, "methanol": ALL - 185 - ALKENES - RINGS, "xylenes": 0.40 * RINGS, "benzene": 0.36 * RINGS, "toluene": 0.23 * RINGS}
assert {k: round(v) for k, v in WORLD20.items()} == {"ammonia": 185, "ethene": 162, "propene": 113, "methanol": 102, "xylenes": 46, "benzene": 42, "toluene": 27}
FORMULA = {"ethene": "C2H4", "propene": "C3H6", "methanol": "CH4O", "xylenes": "C8H10", "benzene": "C6H6", "toluene": "C7H8", "butadiene": "C4H6"}


def carbon_part(formula):
    """The share of the mass that is carbon."""
    n = int("".join(ch for ch in formula.split("H")[0] if ch.isdigit()) or 1)
    return n * molar("C") / molar(formula)


assert [round(100 * carbon_part(f), 1) for f in ("C2H4", "C2H6O", "C6H12O6")] == [85.6, 52.1, 40.0]
STUFF = sum((WORLD20 | {"butadiene": 0.05 * ALKENES})[k] * carbon_part(f) for k, f in FORMULA.items())      # carbon in the primary chemicals, Mt
SMOKE = 1000 * molar("C") / molar("CO2")                            # carbon in one billion tonnes of carbon dioxide, zanonzotin2024
CARBON = (STUFF, SMOKE)
assert round(STUFF, -1) == 390 and round(SMOKE) == 273 and round(100 * STUFF / (STUFF + SMOKE)) == 59
assert round(233.9 / 8.2, 1) == 28.5 and round(233.9 * carbon_part("C2H4")) == 200 and round(30e9 / 42 / 1e6) == 714        # t: 30 EJ with 42 GJ/t

# ------------------------------------------------------------------------------------------ three trees of the United States in 1997: tonnes of the trunk in each branch
C2, C3, NH3 = molar("C2H4"), molar("C3H6"), molar("NH3")


def _rest(whole, parts):
    return [*parts, ("everything else", whole - sum(p[1] for p in parts))]


ETHENE97 = (48.3 * LB, _rest(48.3 * LB, [                           # doeethylene2000; PVC from doechemistry2000, table 1-18
    ("polyethylene", 27.0 * LB), ("dichloroethane", 20.2 * LB * C2 / molar("C2H4Cl2")), ("ethylene oxide", 7.1 * LB * C2 / molar("C2H4O")),
    ("ethylbenzene", 13.9 * LB * C2 / molar("C8H10"))]))
PVC, GLYCOL, STYRENE, FOAM = (m * LB * C2 / molar(f) for m, f in ((10.9, "C2H3Cl"), (5.6, "C2H6O2"), (11.4, "C8H8"), (6.4, "C8H8")))
assert [round(t, 1) for _, t in ETHENE97[1]] == [12.2, 2.6, 2.1, 1.7, 3.3] and round(ETHENE97[0], 1) == 21.9
assert [round(t, 1) for t in (PVC, GLYCOL, STYRENE, FOAM)] == [2.2, 1.1, 1.4, 0.8]
PROPENE97 = (28.7 * LB, _rest(28.7 * LB, [                          # doepropylene2000, cumene and isopropyl alcohol from doebtx2000 and doechemistry2000
    ("polypropylene", 13.3 * LB), ("propylene oxide", 3.9 * LB * C3 / molar("C3H6O")), ("acrylonitrile", 3.3 * LB * C3 / molar("C3H3N")), ("cumene", 5.8 * LB * C3 / molar("C9H12")),
    ("propan-2-ol", 1.4 * LB * C3 / molar("C3H8O"))]))
assert [round(t, 1) for _, t in PROPENE97[1]] == [6.0, 1.3, 1.2, 0.9, 0.4, 3.2] and round(PROPENE97[0], 1) == 13.0
AMMONIA97 = (28.4 * LB, _rest(28.4 * LB, [                          # doeagricultural2000; the phosphate is counted with two ammonium ions
    ("urea", 11.8 * LB * TONNE["urea from ammonia"]), ("ammonium phosphates", 18.9 * LB * 2 * NH3 / molar("N2H9PO4")), ("nitric acid", 13.5 * LB * TONNE["nitric acid from ammonia"]),
    ("ammonium sulfate", 4.1 * LB * 2 * NH3 / molar("N2H8SO4"))]))
assert [round(t, 1) for _, t in AMMONIA97[1]] == [3.0, 2.2, 1.7, 0.5, 5.5] and round(AMMONIA97[0], 1) == 12.9

# ------------------------------------------------------------------------------------------ one tonne in a cracker, percent of the mass, doeethylene2000
CRACKER = {"ethene": 31, "propene": 16, "four carbon atoms": 9, "methane": 17, "hydrogen": 2}
CRACKER["liquids, with benzene"] = 100 - sum(CRACKER.values())
assert CRACKER["liquids, with benzene"] == 25


# ------------------------------------------------------------------------------------------ two products, one price
ACETONE = TONNE["propanone with phenol"]                            # t of the second product with one tonne of the first
COST = 100 + 0.62 * 50                                              # what one run costs, in the money of the figure


def price(b, much=0.62):
    """What a tonne of A must bring when B brings b."""
    return COST - much * b


assert round(ACETONE, 2) == 0.62 and price(50) == 100 and price(0) == 131 and round(price(-40), 1) == 155.8

# ------------------------------------------------------------------------------------------ what other carbon would need for the ethene of the world
CELLULOSE = molar("C6H10O5")
WOOD = 233.9 / (0.45 * 2 * C2 / CELLULOSE)                          # million tonnes of dry wood through sugar and alcohol, with nothing lost on the way
NEEDS = {"wood": WOOD, "wood cut": 4000 * 0.5}                      # wikipediawood2026: 4 billion m³ in a year; half a tonne for one is our round number
assert round(2 * C2 / CELLULOSE, 2) == 0.35 and round(WOOD, -2) == 1500


def years():
    """The table of data/T4/tonnes-over-time: {name: [(year, million tonnes)]}."""
    with open(HERE / "data/T4/tonnes-over-time/extract/world.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return {name: [(int(r["year"]), float(r[key]) / 1e6) for r in rows if r[key] and int(r["year"]) >= 1970]
            for name, key in (("salt", "salt_t"), ("phosphate rock", "phosphate_rock_t"), ("ammonia", "ammonia_t_N"), ("sulfur", "sulfur_t_S"))}


# ------------------------------------------------------------------------------------------ the ten raw materials: name, what it gives, an example, colour
RAW = (("oil", "C, H", "bottle, polish", "#374151"), ("natural gas", "H, C", "fertilizer", "#1F6FB8"), ("coal", "C, H", "iron, dyes", "#111827"), ("wood and crops", "C, H, O", "paper, cotton", "#2F7D32"),
       ("air", "N, O", "fertilizer", "#0EA5C6"), ("water", "H, O", "in most plants", "#1D4ED8"), ("salt", "Na, Cl", "soap, pipes", "#6D28D9"), ("sulfur", "S", "acid, rubber", "#A16207"),
       ("phosphate rock", "P", "fertilizer", "#C2410C"), ("ores and stones", "metals, Si, Ca", "steel, glass", "#7C4A2D"))


# ------------------------------------------------------------------------------------------ graphs
def graph(c, where, xr, yr, xt, yt, xname="", yname="", over=0.18, low=0.78, high=0.42, **kw):
    """A frame with its axes. The name of the upright axis stands over it, the other one under the middle of the graph."""
    f = ph.Frame(c, xr, yr, box=where)
    f.axes("", "", xticks=xt, yticks=yt, over=over, **kw)
    if xname:
        words(c, (where[0] + where[2]) / 2, where[1] - low, xname)
    if yname:
        words(c, where[0] - 0.35, where[3] + high, yname, pos="right")
    return f


def rect(c, x0, y0, x1, y1, colour="ink", fill=None, k=0.85, width=1.0, layer=FILL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(fill, k) if fill else None, color=colour, width=width, layer=layer)


def box(c, x0, y0, x1, y1, colour=GREY, k=0.94, width=0.9):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=colour, width=width, fill=tint(colour, k), layer=BACK)


# ------------------------------------------------------------------------------------------ branches
def band(c, p, q, w0, w1=None, colour=MASS, k=0.55, n=40):
    """A branch from p to q, both the middle of its ends. It is w0 cm thick at p and w1 at q."""
    w1 = w0 if w1 is None else w1
    up, down = [], []
    for i in range(n + 1):
        t = i / n
        s = t * t * (3 - 2 * t)
        x, y, h = p[0] + t * (q[0] - p[0]), p[1] + s * (q[1] - p[1]), (w0 + t * (w1 - w0)) / 2
        up.append((x, y + h))
        down.append((x, y - h))
    c.path([*up, *reversed(down)], closed=True, color=tint(colour, max(k - 0.3, 0)), width=0.5, fill=tint(colour, k), layer=BACK)


def split(c, x, y, scale, parts, xe, ys, colours=None, ks=None):
    """A trunk that ends at (x, y) comes apart: parts are tonnes from the top to the bottom, ys the heights of their ends at xe."""
    top = y + scale * sum(parts) / 2
    for i, (m, ye) in enumerate(zip(parts, ys, strict=True)):
        w = scale * m
        band(c, (x, top - w / 2), (xe, ye), w, colour=colours[i] if colours else MASS, k=ks[i] if ks else 0.55)
        top -= w


def tree(c, name, whole, parts, ys, scale=0.2, x=(0.3, 2.3, 5.2), y=4.4, uses=(), at=5.4, rest=True):
    """The trunk with its first branches. ys are the heights of the ends, and uses the words behind each branch."""
    band(c, (x[0], y), (x[1], y), scale * whole, colour=MASS, k=0.4)
    words(c, (x[0] + x[1]) / 2, y, [name, f"{whole:.1f}"], colour="#FFFFFF" if scale * whole > 1.2 else "ink")
    grey = [GREY if (rest and i == len(parts) - 1) else MASS for i in range(len(parts))]
    split(c, x[1], y, scale, [m for _, m in parts], x[2], ys, colours=grey, ks=[0.8 if g == GREY else 0.55 for g in grey])
    for (what, m), ye, use in zip(parts, ys, uses, strict=True):
        words(c, at, ye + (0.21 if use else 0), f"{what} {m:.1f}", pos="right")
        if use:
            words(c, at, ye - 0.21, use, pos="right", colour="mutedtext")


# ------------------------------------------------------------------------------------------ things
def bottle(c, x, y, h=1.6, colour="#1F6FB8", k=0.8, **kw):
    """A bottle that stands at (x, y)."""
    w = 0.19 * h
    pts = [(-w, 0), (w, 0), (w, 0.58 * h), (0.42 * w, 0.8 * h), (0.42 * w, 0.92 * h), (-0.42 * w, 0.92 * h), (-0.42 * w, 0.8 * h), (-w, 0.58 * h)]
    c.path([(x + a, y + b) for a, b in pts], closed=True, color=colour, width=1.1, fill=tint(colour, k), layer=FILL, **kw)
    rect(c, x - 0.5 * w, y + 0.92 * h, x + 0.5 * w, y + h, colour=colour, fill=colour, k=0.3)


def tumbler(c, x, y, h=1.1, colour="#0EA5C6"):
    a, b = 0.28 * h, 0.36 * h
    c.path([(x - b, y + h), (x - a, y), (x + a, y), (x + b, y + h)], closed=True, color=colour, width=1.1, fill=tint(colour, 0.9), layer=FILL)
    c.segment((x - 0.9 * a, y + 0.1 * h), (x + 0.9 * a, y + 0.1 * h), color=colour, width=0.7)


def can(c, x, y, h=1.2, colour="#6B7280"):
    w = 0.27 * h
    c.path([(x - w, y + 0.06 * h), (x - 0.8 * w, y), (x + 0.8 * w, y), (x + w, y + 0.06 * h), (x + w, y + 0.9 * h), (x + 0.8 * w, y + h), (x - 0.8 * w, y + h), (x - w, y + 0.9 * h)],
           closed=True, color=colour, width=1.1, fill=tint(colour, 0.75), layer=FILL)
    c.segment((x - w, y + 0.9 * h), (x + w, y + 0.9 * h), color=colour, width=0.7)


def loaf(c, x, y, h=0.9, colour="#A16207"):
    c.path([(x - 0.8 * h, y), (x + 0.8 * h, y), (x + 0.8 * h, y + 0.5 * h), (x + 0.95 * h, y + 0.68 * h), (x + 0.7 * h, y + 0.95 * h), (x, y + h), (x - 0.7 * h, y + 0.95 * h),
            (x - 0.95 * h, y + 0.68 * h), (x - 0.8 * h, y + 0.5 * h)], closed=True, color=colour, width=1.1, fill=tint(colour, 0.7), layer=FILL)


def spoon(c, x, y, h=1.4, colour="#4B5563"):
    c.path([(x + 0.13 * h * a, y + h * (0.8 + 0.18 * b)) for a, b in ((0, -1), (0.75, -0.6), (1, 0), (0.75, 0.7), (0, 1), (-0.75, 0.7), (-1, 0), (-0.75, -0.6))], closed=True, color=colour, width=1.1,
           fill=tint(colour, 0.7), layer=FILL)
    c.segment((x, y), (x, y + 0.62 * h), color=colour, width=2.4)


def salt(c, x, y, h=1.0, colour="#6D28D9"):
    """A salt shaker."""
    c.path([(x - 0.3 * h, y), (x + 0.3 * h, y), (x + 0.2 * h, y + 0.7 * h), (x - 0.2 * h, y + 0.7 * h)], closed=True, color=colour, width=1.1, fill=tint(colour, 0.88), layer=FILL)
    rect(c, x - 0.22 * h, y + 0.7 * h, x + 0.22 * h, y + h, colour=colour, fill=colour, k=0.4)
    for a in (-0.1, 0, 0.1):
        c.circle((x + a * h, y + 0.88 * h), 0.025 * h, color="#FFFFFF", width=0.4, fill="#FFFFFF", layer=MARK)


def shirt(c, x, y, h=1.5, colour="#0F6868", k=0.75):
    pts = [(-0.3, 0), (0.3, 0), (0.3, 0.6), (0.5, 0.48), (0.62, 0.72), (0.28, 0.97), (0.13, 1.0), (0, 0.9), (-0.13, 1.0), (-0.28, 0.97), (-0.62, 0.72), (-0.5, 0.48), (-0.3, 0.6)]
    c.path([(x + a * h, y + b * h) for a, b in pts], closed=True, color=colour, width=1.1, fill=tint(colour, k), layer=FILL)


def tank(c, x, y, r, colour=MASS, h=None):
    """A round tank as high as it is wide, seen a little from above, with its foot at (x, y)."""
    h = 2 * r if h is None else h
    rim = [(x + r * a, y + h + 0.26 * r * b) for a, b in _ring()]
    foot = [(x + r * a, y + 0.26 * r * b) for a, b in _ring()]
    low = foot[36:]
    c.path([(x - r, y + h), *low, (x + r, y + h)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.75), layer=FILL)
    c.path(rim, closed=True, color=colour, width=1.0, fill=tint(colour, 0.9), layer=MARK)


def _ring(n=72):
    return [(math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)) for i in range(n)]


def truck(c, x, y, h=0.6, colour=GREY):
    rect(c, x, y + 0.18 * h, x + 1.9 * h, y + 0.95 * h, colour=colour, fill=colour, k=0.75, width=0.9)
    c.path([(x + 1.95 * h, y + 0.18 * h), (x + 2.6 * h, y + 0.18 * h), (x + 2.6 * h, y + 0.55 * h), (x + 2.35 * h, y + 0.8 * h), (x + 1.95 * h, y + 0.8 * h)], closed=True, color=colour, width=0.9,
           fill=tint(colour, 0.5), layer=FILL)
    for a in (0.4, 1.4, 2.25):
        c.circle((x + a * h, y + 0.15 * h), 0.15 * h, color="ink", width=0.9, fill="#FFFFFF", layer=MARK)


def ball(c, x, y, r=0.2, colour="#374151", k=0.0):
    c.circle((x, y), r, color=colour, width=0.8, fill=tint(colour, k) if k else colour, layer=MARK)


def burst(c, x, y, r=0.5, colour=ENERGY):
    """Something that burns."""
    c.path([(x + r * a, y + r * b) for a, b in ((-0.55, 0), (-0.6, 0.6), (-0.25, 0.4), (0.05, 1.3), (0.3, 0.6), (0.6, 0.75), (0.55, 0))], closed=True, color=colour, width=1.1, fill=tint(colour, 0.7), layer=FILL)
