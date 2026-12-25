"""Shared by the figures of M1, Chapter 8: words, frames and graphs, the numbers of styrene and of the other monomers, chains
with a living or a closed end, and formulas with their middle at a given place."""

import csv
import math

from _m1 import CAP, GREY, ONE, RADICAL, RIGHT, STRUT, THREE, TWO, WRONG, bead, brackets, chain, cross, hook, page, tint, unit, walk
from _m1_numbers import CEILING, GLASS, MELTING, PURE, STYRENE, R, ceiling, left

from chb.figlib import BACK, FULL, MARK, figure, molecules
from chb.figlib import physics as ph
from chb.figlib.tikz import FILL, Canvas

W = 2.54 * FULL                                           # the width of the page in centimetres
HOT, COLD = "#B45309", "#1D4ED8"
KCAL = 4.184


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


def dot(c, p, kind="full", colour=ONE, r=0.09):
    """A point: full, open or a square."""
    x, y = p
    if kind == "square":
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour, color=colour, width=1.0, layer=MARK)
    else:
        c.circle((x, y), r, fill=colour if kind == "full" else "white", color=colour, width=1.2, layer=MARK)


def drops(c, p, q, colour="muted"):
    """A dashed line from p to q."""
    c.segment(p, q, color=colour, width=0.8, dash="dashed")


def shape(c, name, x, y, **kw):
    """The skeletal formula of a record with its middle at (x, y)."""
    mol = molecules.structure(f"structures/{name}.yaml")
    b = molecules.skeletal(Canvas(), mol, **kw).box
    return molecules.skeletal(c, mol, at=(x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), **kw)


def repeat(c, name, x, y, swap=False, **kw):
    """The repeat unit between brackets that comes from the monomer of a record. With swap the two groups change places."""
    mol = molecules.structure(f"structures/{name}.yaml")
    if swap:
        mol.bonds = list(reversed(mol.bonds))
    return unit(c, mol, (x, y), **kw)


def free(c, p, r=0.1):
    """A free monomer: an open ball."""
    c.circle(p, r, fill="white", color=ONE, width=1.2, layer=MARK)


def spots(n, box, seed, gap=0.3, away=()):
    """n places in the box that keep a distance from each other and from the places in `away`."""
    import random
    dice, out = random.Random(seed), []
    x0, y0, x1, y1 = box
    for _ in range(20000):
        if len(out) == n:
            return out
        p = (dice.uniform(x0, x1), dice.uniform(y0, y1))
        if all(math.dist(p, q) > gap for q in (*out, *away)):
            out.append(p)
    raise ValueError(f"only {len(out)} of {n} places")


def closed(c, p, r=0.1):
    """A closed end: a grey square."""
    x, y = p
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=CAP, color=CAP, width=0.8, layer=MARK)


def strand(c, places, ends="**", r=0.1):
    """A chain whose two ends are living (*), closed (x) or just units (-)."""
    chain(c, places, r=r)
    for p, k in ((places[0], ends[0]), (places[-1], ends[1])):
        if k == "*":
            bead(c, p, "*", 0.85 * r)
        elif k == "x":
            closed(c, p, 1.25 * r)


def heats():
    """The rows of the table of 1950: (monomer, kilojoules, states)."""
    with open("data/M1/heats-of-growth/extract/heats.csv", newline="", encoding="utf-8") as f:
        return [(r["monomer"], round(KCAL * float(r["kcal"]), 1), r["states"]) for r in csv.DictReader(f)]


def entropies():
    """{monomer: the entropy of growth in J/(mol K)}, the polymer minus the liquid."""
    with open("data/M1/heats-of-growth/extract/entropies.csv", newline="", encoding="utf-8") as f:
        return {r["monomer"]: round(float(r["polymer"]) - float(r["liquid"]), 1) for r in csv.DictReader(f)}


HEAT = {}                                                 # the last row for each monomer that ends as a solid
for _name, _kj, _states in heats():
    if _states == "liquid to solid":
        HEAT.setdefault(_name, []).append(_kj)
assert HEAT["styrene"] == [67.4, 69.9] and HEAT["alpha-methylstyrene"] == [36.8, 42.3] and HEAT["methyl methacrylate"] == [54.4]
assert entropies() == {"styrene": -103.9, "methyl methacrylate": -119.9, "alpha-methylstyrene": -107.0, "isoprene": -98.9}

__all__ = ["BACK", "CAP", "CEILING", "COLD", "FILL", "FULL", "GLASS", "GREY", "HEAT", "HOT", "MARK", "MELTING", "ONE", "PURE", "R", "RADICAL", "RIGHT",
           "STRUT", "STYRENE", "THREE", "TWO", "W", "WRONG", "bead", "brackets", "ceiling", "chain", "closed", "cross", "dot", "drops", "entropies", "figure",
           "free", "graph", "heats", "hook", "left", "lines", "math", "molecules", "page", "panel", "ph", "repeat", "shape", "spots", "strand", "tint", "unit",
           "walk", "words"]
