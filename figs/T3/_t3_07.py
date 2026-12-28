"""Shared by the figures of T3, Chapter 7: the best yields from formulas, the harvests of `data/T3/crop-yields`, the areas for one tonne,
and the drawings of a bottle, a stalk of cane, a chain and a lorry.

Young carbon is a blue ring or a blue area, and old carbon is a dark one. Each number is computed here, and an `assert` compares it
with the text.
"""

import csv
import math
import random
from pathlib import Path

from _t3 import FILL, GREY, MARK, STRUT, tint
from _t3_numbers import molar

YOUNG, OLD, OXYGEN = "#1F6FB8", "#30343B", "#B91C1C"
STALK, SOIL = "#A08220", "#7A5C3E"
ROOT = Path(__file__).resolve().parents[2]

SUGAR, CO2, H2O = molar("C6H12O6"), molar("CO2"), molar("H2O")
# product: molecules from one glucose, formula, molecules of CO2 and of water that leave
WAYS = {"polylactide": (2, "C3H4O2", 0, 2), "HMF": (1, "C6H6O3", 0, 3), "ethanol": (2, "C2H6O", 2, 0), "ethene": (2, "C2H4", 2, 2), "isobutene": (1, "C4H8", 2, 2)}


def best(name):
    """Percent of the mass of glucose that goes into the product, into carbon dioxide and into water."""
    n, f, c, w = WAYS[name]
    out = 100 * n * molar(f) / SUGAR, 100 * c * CO2 / SUGAR, 100 * w * H2O / SUGAR
    assert abs(sum(out) - 100) < 0.01
    return out


assert [round(best(k)[0], 1) for k in WAYS] == [80.0, 70.0, 51.1, 31.1, 31.1]
assert round(best("ethene")[1], 1) == 48.9 and round(best("ethene")[2], 1) == 20.0

HELD = CO2 / molar("CH2")                                          # kg of carbon dioxide behind 1 kg of polyethylene
assert round(HELD, 2) == 3.14
W_SUGAR, W_STARCH = 4 * molar("C2H4") / molar("C12H22O11"), 2 * molar("C2H4") / molar("C6H10O5")
assert (round(W_SUGAR, 3), round(W_STARCH, 3)) == (0.328, 0.346)
CROPS = {"cane": (75, 0.14 * W_SUGAR), "beet": (63, 0.18 * W_SUGAR), "maize": (5.8, 0.60 * W_STARCH)}


def hectares(crop, harvest=None, part=0.85):
    """The hectares for one tonne of ethene in each year."""
    q, k = CROPS[crop]
    return 1 / ((harvest or q) * k * part)


assert [round(hectares(k), 2) for k in CROPS] == [0.34, 0.32, 0.98]


def harvests(crop, place):
    """The harvest in t on a hectare for each year, from the table of Our World in Data."""
    with open(ROOT / "data/T3/crop-yields/extract/yields.csv", encoding="utf8") as f:
        return [(int(r["year"]), float(r["t_per_ha"])) for r in csv.DictReader(f) if (r["crop"], r["place"]) == (crop, place)]


# ---------------------------------------------------------------------------------------------- drawings
def bottle(c, x, y, h, colour=GREY, label=(), layer=FILL, fill=0.86, size="small"):
    """A bottle with a cap that stands on (x, y) and is h high. label is a list of lines on its belly."""
    r, n = 0.21 * h, 0.075 * h
    side = [(r, 0.05 * h), (r, 0.60 * h), (0.85 * r, 0.70 * h), (n, 0.82 * h), (n, 0.90 * h)]
    out = [(x - 0.9 * r, y), (x + 0.9 * r, y), *[(x + a, y + b) for a, b in side], *[(x - a, y + b) for a, b in reversed(side)]]
    c.path(out, closed=True, color=colour, width=1.1, fill=tint(colour, fill), layer=layer)
    c.polygon([(x - 1.25 * n, y + 0.90 * h), (x + 1.25 * n, y + 0.90 * h), (x + 1.25 * n, y + h), (x - 1.25 * n, y + h)], fill=tint(colour, 0.35), color=colour, width=0.9, layer=layer)
    if label:
        c.polygon([(x - r, y + 0.16 * h), (x + r, y + 0.16 * h), (x + r, y + 0.52 * h), (x - r, y + 0.52 * h)], fill="white", color=colour, width=0.7, layer=layer)
        for k, t in enumerate(label):
            c.text((x, y + 0.34 * h + 0.36 * ((len(label) - 1) / 2 - k)), STRUT + t, pos="center", size=size)


def bag(c, x, y, h, colour=GREY):
    """A carrier bag that stands on (x, y), h high without its two handles."""
    w = 0.42 * h
    c.path([(x - w, y), (x + w, y), (x + 0.9 * w, y + h), (x - 0.9 * w, y + h)], closed=True, color=colour, width=1.1, fill=tint(colour, 0.8), layer=FILL)
    for s in (-0.4, 0.4):
        c.path([(x + s * w + 0.3 * w * math.cos(t), y + h + 0.45 * w * math.sin(t)) for t in [math.pi * i / 12 for i in range(13)]], color=colour, width=1.3, layer=FILL)


def cane(c, x, y, h, seed=1, leaves=5, width=2.6):
    """A stalk of cane from (x, y) up, with knots and long leaves."""
    rnd = random.Random(seed)
    top = y + 0.72 * h
    c.segment((x, y), (x, top), color=tint(STALK, 0.25), width=width, layer=FILL)
    n = max(round(0.72 * h / 0.35), 2)
    for i in range(1, n):
        yy = y + (top - y) * i / n
        c.segment((x - 0.05, yy), (x + 0.05, yy), color=STALK, width=0.9, layer=MARK)
    for k in range(leaves):
        s = -1 if k % 2 else 1
        a, b = 0.24 * h * rnd.uniform(0.7, 1.05), 0.28 * h * rnd.uniform(0.75, 1.0)
        y0 = top - 0.06 * h * (k // 2)
        c.path([(x + s * a * t, y0 + b * (1.9 * t - 1.35 * t * t)) for t in [i / 12 for i in range(13)]], color=STALK, width=1.0, layer=FILL)


def ground(c, x0, x1, y, colour=SOIL):
    """A line of ground with short strokes under it."""
    c.segment((x0, y), (x1, y), color=colour, width=1.2)
    n = round((x1 - x0) / 0.3)
    for i in range(n):
        x = x0 + (i + 0.6) * (x1 - x0) / n
        c.segment((x, y - 0.03), (x - 0.12, y - 0.18), color=colour, width=0.6)


def tree(c, x, y, h, colour=STALK):
    """A tree as a trunk and a round crown."""
    c.segment((x, y), (x, y + 0.5 * h), color=SOIL, width=2.2, layer=FILL)
    c.circle((x, y + 0.68 * h), 0.32 * h, fill=tint(colour, 0.6), color=colour, width=0.9, layer=FILL)


def atom(c, x, y, sign, colour="ink", size="small"):
    """The sign of an atom on a white spot, so that the bonds end at it."""
    c.circle((x, y), 0.17, fill="white", color=None, layer=MARK)
    c.text((x, y), STRUT + sign, pos="center", color=colour, size=size, gap=0)


def lorry(c, x, y, w, h, colour=GREY):
    """A lorry that drives to the right: the lower left corner of its load is at (x, y). Gives the middle of the load."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill="white", color=colour, width=1.1, layer=FILL)
    c.path([(x + w + 0.12, y), (x + w + 1.0, y), (x + w + 1.0, y + 0.5 * h), (x + w + 0.75, y + 0.85 * h), (x + w + 0.12, y + 0.85 * h)], closed=True, color=colour, width=1.1, fill=tint(colour, 0.7), layer=FILL)
    c.segment((x, y - 0.05), (x + w + 1.0, y - 0.05), color=colour, width=1.8)
    for a in (0.45, 0.95, w - 0.4, w + 0.6):
        c.circle((x + a, y - 0.2), 0.2, fill=tint(colour, 0.3), color=colour, width=0.9, layer=MARK)
    return x + w / 2, y + h / 2


__all__ = ["CO2", "CROPS", "H2O", "HELD", "OLD", "OXYGEN", "SOIL", "STALK", "SUGAR", "WAYS", "W_STARCH", "W_SUGAR", "YOUNG", "atom", "bag", "best", "bottle", "cane", "ground",
           "harvests", "hectares", "lorry", "math", "molar", "random", "tree"]
