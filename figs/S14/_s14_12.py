"""Shared by the figures of S14, Chapter 12: the thirty substances and the ten cards of the data lab, formulas as labels, the
four nets in space, and small things of the lab.

The numbers come from data/S14/thirty-substances and from nowhere else, so a change in the table changes the figures. The four
kinds of structure keep the colours and the signs of the whole volume.
"""

import csv
import math
import re
from pathlib import Path

from _s14 import GIANT, IONIC, MARK, METALLIC, MINUS, MOLECULAR, PLUS, STRUCTURES, badge, page, table
from _s14_02 import PAPER, STEEL, View, block, ion
from _s14_tags import STRUT, box, link, part
from chb.figlib import FILL, tint

DATA = Path(__file__).resolve().parents[2] / "data" / "S14" / "thirty-substances" / "extract"
KINDS = ("molecular", "ionic", "metallic", "giant")
UNSURE = "#86198F"                                 # neither of the four: the pile "not sure"
COLOUR = {**STRUCTURES, "between": UNSURE}
NAME = {"molecular": "small molecules", "ionic": "ions", "metallic": "metal", "giant": "giant covalent"}


def _read(name):
    with open(DATA / name, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for key in ("melts_C", "gas_C"):
            r[key] = float(r[key]) if r[key] else None
        r["first_C"] = r["melts_C"] if r["melts_C"] is not None else r["gas_C"]      # where the solid ends
    return rows


def thirty():
    return _read("thirty.csv")


def unknowns():
    return _read("unknowns.csv")


def tex(formula):
    """CH3OH as a label. The formula of sugar is long, so the word stands for it."""
    if formula == "C12H22O11":
        return r"\text{sugar}"
    return r"\mathrm{" + re.sub(r"(\d+)", r"_{\1}", formula) + "}"


def degrees(value):
    return "$" + (f"{value:,.0f}".replace(",", "{,}")) + "$" if value is not None else "none"


def balls(c, view, atoms, sticks=(), label=None):
    """Atoms (place, radius in cm, colour) and sticks (a, b, colour) between the atoms with these numbers, from back to front.
    A stick has two halves, so that it goes behind one ball and in front of another."""
    items = [(view.depth(p), 1, (p, r, colour)) for p, r, colour in atoms]
    for a, b, colour in sticks:
        p, q = atoms[a][0], atoms[b][0]
        m = tuple((u + v) / 2 for u, v in zip(p, q, strict=True))
        for u, v in ((p, m), (m, q)):
            items.append((view.depth(tuple((s + t) / 2 for s, t in zip(u, v, strict=True))) - 1e-3, 0, (u, v, colour)))
    for _, kind, what in sorted(items, key=lambda t: t[:2]):
        if kind:
            p, r, colour = what
            c.circle(view(p), r, fill=colour, color="white", width=0.5)
            if label == "plus":
                x, y = view(p)
                s = 0.45 * r
                c.segment((x - s, y), (x + s, y), color="white", width=0.9)
                c.segment((x, y - s), (x, y + s), color="white", width=0.9)
        else:
            c.segment(view(what[0]), view(what[1]), color=what[2], width=1.6)


def _corners(basis):
    """All sites of one cell, with the ones on its faces and corners, around the middle of the cell."""
    out = []
    for site in basis:
        for i in range(-1, 2):
            for j in range(-1, 2):
                for k in range(-1, 2):
                    p = tuple(a + b for a, b in zip(site, (i, j, k), strict=True))
                    if all(-1e-9 <= t <= 1 + 1e-9 for t in p):
                        out.append((p, tuple(t - 0.5 for t in p)))
    return out


FACES = [(0.0, 0.0, 0.0), (0.5, 0.5, 0.0), (0.0, 0.5, 0.5), (0.5, 0.0, 0.5)]
TURNS = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]        # the four directions of the molecules in solid CO2


def net_ionic(c, x, y, s):
    block(c, View(x, y, s / 2.3, 24, 18), 3)


def net_metal(c, x, y, s):
    atoms = [(p, 0.27 * s, tint(METALLIC, 0.12)) for _, p in _corners(FACES)]
    balls(c, View(x, y, s, 24, 18), atoms, label="plus")


def net_giant(c, x, y, s):
    at = [p for _, p in _corners(FACES + [tuple(t + 0.25 for t in f) for f in FACES])]
    near = math.sqrt(3) / 4
    sticks = [(i, j, "#6B7280") for i in range(len(at)) for j in range(i) if abs(math.dist(at[i], at[j]) - near) < 1e-6]
    joined = sorted({i for a, b, _ in sticks for i in (a, b)})
    new = {i: k for k, i in enumerate(joined)}
    balls(c, View(x, y, s, 24, 18), [(at[i], 0.085 * s, GIANT) for i in joined], [(new[a], new[b], colour) for a, b, colour in sticks])


def net_molecules(c, x, y, s):
    """Solid carbon dioxide: one molecule at each corner and each face of a cube of 562 pm, 116 pm from C to O."""
    atoms, sticks = [], []
    for site, turn in zip(FACES, TURNS, strict=True):
        for _, p in _corners([site]):
            d = 116 / 562 / math.sqrt(3)
            n = len(atoms)
            atoms.append((p, 0.085 * s, "#4B5563"))
            for sign in (-1, 1):
                atoms.append((tuple(a + sign * d * t for a, t in zip(p, turn, strict=True)), 0.085 * s, PLUS))
                sticks.append((n, len(atoms) - 1, "#4B5563"))
    balls(c, View(x, y, s, 24, 18), atoms, sticks)


NETS = {"molecular": net_molecules, "ionic": net_ionic, "metallic": net_metal, "giant": net_giant}


def cup(c, x, y, w=1.3, h=1.4, level=0.0, liquid="#DCEBF7", number=None):
    """An open cup with straight walls, its foot at the middle (x, y). level is the part that is full."""
    if level:
        c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * h), (x - w / 2, y + level * h)], closed=True, color=None, fill=liquid, layer=FILL)
        c.segment((x - w / 2, y + level * h), (x + w / 2, y + level * h), color="#7FA8C9", width=0.8)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color="ink", width=1.2)
    if number is not None:
        c.text((x, y), str(number), pos="below", gap=3)


def heap(c, x, y, w, h, colour="#F3F4F6", edge="#6B7280", grains=0, seed=1):
    """A heap of a powder with its foot at (x, y)."""
    n = 24
    pts = [(x - w / 2 + w * k / n, y + h * math.sin(math.pi * k / n) ** 1.3) for k in range(n + 1)]
    c.path(pts, closed=True, color=edge, width=0.8, fill=colour)
    for k in range(grains):
        t = ((k * 0.618 + seed * 0.37) % 1.0) * 0.8 + 0.1
        u = ((k * 0.414 + seed * 0.23) % 1.0) * 0.75 + 0.1
        top = h * math.sin(math.pi * t) ** 1.3
        q = 0.035
        px, py = x - w / 2 + w * t, y + u * top
        c.path([(px - q, py - q), (px + q, py - q), (px + q, py + q), (px - q, py + q)], closed=True, color=edge, width=0.5)


def small(kind, w=0.62, h=0.42):
    """A cell for table(): the sign of a kind."""
    return lambda c, x, y: badge(c, x, y, kind, w, h)


__all__ = ["COLOUR", "FILL", "GIANT", "IONIC", "KINDS", "MARK", "METALLIC", "MINUS", "MOLECULAR", "NAME", "NETS", "PAPER", "PLUS", "STEEL", "STRUCTURES",
           "STRUT", "UNSURE", "View", "badge", "balls", "box", "cup", "degrees", "heap", "ion", "link", "page", "part", "small", "table", "tex", "thirty",
           "tint", "unknowns"]
