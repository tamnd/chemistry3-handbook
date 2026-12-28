"""Shared by the figures of E3, Chapter 13: fruits, sacks and labels, the table of the 33 honeys, and molecules that are drawn from a SMILES."""

import csv

from _e3_05 import ring, sk, spot
from _e3_07 import atom, flat
from _e3_11 import (
    ACID,
    BACK,
    COLD,
    COMPUTED,
    FAT_LIGHT,
    FULL,
    GREY,
    GUARD,
    HEAT,
    INK,
    LIVE,
    MARK,
    SUGAR,
    WATER,
    WRONG,
    card,
    cross,
    dashed,
    dot,
    figure,
    graph,
    hook,
    lines,
    math,
    np,
    page,
    panel,
    tens,
    tint,
    way,
    words,
)
from chb import molecule as mole
from chb.figlib import Canvas, molecules

SMALL = "footnotesize"
RED, ORANGE, YELLOW, LEAF, MOULD = "#DC2626", "#EA580C", "#CA8A04", "#15803D", "#4D7C0F"


def lemon(c, x, y, r=0.55):
    """A lemon that lies on its side, with its middle at (x, y)."""
    pts = []
    for k in range(73):
        t = math.radians(5 * k)
        tip = 0.28 * r * (math.exp(-(math.sin(t / 2) / 0.16) ** 2) + math.exp(-(math.cos(t / 2) / 0.16) ** 2))
        pts.append((x + (1.2 * r + tip) * math.cos(t), y + 0.86 * r * math.sin(t)))
    c.polygon(pts, fill="#FDE047", color=YELLOW, width=1.3)
    c.path([(x - 0.6 * r, y + 0.45 * r), (x - 0.1 * r, y + 0.6 * r)], color="white", width=2.0)


def tomato(c, x, y, r=0.55):
    """A tomato with its small green star."""
    c.polygon([(x + 1.1 * r * math.cos(t), y + 0.92 * r * math.sin(t)) for t in (math.radians(8 * k) for k in range(45))], fill=tint(RED, 0.25), color=RED, width=1.3)
    star = []
    for k in range(10):
        t = math.radians(90 + 36 * k)
        q = (0.5 if k % 2 == 0 else 0.16) * r
        star.append((x + 1.15 * q * math.cos(t), y + 0.72 * r + 0.55 * q * math.sin(t)))
    c.polygon(star, fill=LEAF, color=LEAF, width=0.8)


def hip(c, x, y, r=0.5):
    """A rose hip with its stalk above and the dry tips of the flower under it."""
    c.path([(x, y + 1.05 * r), (x + 0.25 * r, y + 1.9 * r)], color=LEAF, width=2.0)
    for s in (-0.3, 0.0, 0.3):
        c.segment((x + 0.4 * s * r, y - 1.0 * r), (x + 1.4 * s * r, y - 1.5 * r), color="#78350F", width=1.4)
    c.polygon([(x + 0.8 * r * math.cos(t), y + 1.1 * r * math.sin(t)) for t in (math.radians(8 * k) for k in range(45))], fill=tint(ORANGE, 0.2), color=RED, width=1.3)


def heap(c, x, y, w=1.6, h=0.55, fill="#F3F4F6", color=GREY):
    """A small heap of powder that lies on y."""
    c.polygon([(x - w / 2 + w * k / 20, y + h * math.sin(math.pi * k / 20) ** 1.4) for k in range(21)], fill=fill, color=color, width=1.1)


def sack(c, x, y, w=1.5, h=1.8, fill="#F5E6C8", name=None, color="#92400E"):
    """A sack with a tied neck that stands with its middle on (x, y)."""
    a = w / 2
    c.polygon([(x - 0.85 * a, y), (x + 0.85 * a, y), (x + a, y + 0.25 * h), (x + 0.92 * a, y + 0.62 * h), (x + 0.3 * a, y + 0.82 * h), (x + 0.5 * a, y + h),
               (x - 0.5 * a, y + h), (x - 0.3 * a, y + 0.82 * h), (x - 0.92 * a, y + 0.62 * h), (x - a, y + 0.25 * h)], fill=fill, color=color, width=1.2)
    c.segment((x - 0.32 * a, y + 0.82 * h), (x + 0.32 * a, y + 0.82 * h), color=color, width=2.0)
    if name:
        words(c, x, y + 0.38 * h, name)


def cob(c, x, y, h=1.6, r=0.3):
    """A cob of maize that stands on y, with two leaves."""
    c.polygon([(x + r * math.sin(math.pi * min(1, 0.55 + 0.45 * k / 12)) ** 0.6, y + h * k / 13) for k in range(13)]
              + [(x - r * math.sin(math.pi * min(1, 0.55 + 0.45 * k / 12)) ** 0.6, y + h * k / 13) for k in range(12, -1, -1)], fill="#FDE047", color=YELLOW, width=1.2)
    for s in (-1, 1):
        c.polygon([(x, y - 0.1), (x + s * 1.5 * r, y + 0.35 * h), (x + s * 1.7 * r, y + 0.7 * h), (x + s * 0.7 * r, y + 0.3 * h)], fill=tint(LEAF, 0.4), color=LEAF, width=1.0)


def mould(c, x, y, size=1.0, color=MOULD):
    """A mould as a small bush of threads with round heads."""
    for a in (-50, -25, 0, 25, 50):
        t = math.radians(90 + a)
        q = (x + 0.42 * size * math.cos(t), y + 0.42 * size * math.sin(t))
        c.segment((x, y), q, color=color, width=1.1)
        c.circle(q, 0.075 * size, fill=color, color=color, width=0.5)


def label(c, x0, y0, x1, y1, title):
    """The back of a pack with a head. Gives the height of the first line."""
    card(c, x0, y0, x1, y1, color=INK, fill="white", width=1.2)
    words(c, (x0 + x1) / 2, y1 - 0.38, rf"\textbf{{{title}}}")
    c.segment((x0 + 0.2, y1 - 0.72), (x1 - 0.2, y1 - 0.72), color=GREY, width=0.7)
    return y1 - 1.1


def rows(c, x, y, texts, step=0.48, **kw):
    """Lines of words under each other that begin at x."""
    kw.setdefault("pos", "right")
    for k, t in enumerate(texts):
        words(c, x, y - k * step, t, **kw)


def named(c, x, y, title, texts, color=INK, step=0.45):
    """A bold line and more lines under it, all with their middle at x."""
    words(c, x, y, rf"\textbf{{{title}}}", color=color)
    for k, t in enumerate(texts):
        words(c, x, y - 0.05 - (k + 1) * step, t)


def drawn(c, smiles, xy, x, y, bond=0.5, **kw):
    """A molecule from a SMILES and a list with the place of each atom in bonds, with its middle at (x, y). Gives the function at(n)."""
    mol = mole.read(smiles)
    mol.xy = xy
    b = molecules.skeletal(Canvas(), mol, (0, 0), bond=bond, **kw).box
    d = molecules.skeletal(c, mol, (x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), bond=bond, **kw)
    return lambda n: d.at[n]


def honeys():
    """The 33 jars as dictionaries, with the two isotope values as numbers. A value of the protein can be missing."""
    out = []
    with open("data/E3/honey-isotopes/extract/honeys.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.append({"honey": float(r["honey_permil"]), "protein": float(r["protein_permil"]) if r["protein_permil"].strip() else None, "call": r["call_of_the_authors"]})
    return out


__all__ = ["ACID", "BACK", "COLD", "COMPUTED", "FAT_LIGHT", "FULL", "GREY", "GUARD", "HEAT", "INK", "LEAF", "LIVE", "MARK", "MOULD", "ORANGE", "RED", "SMALL", "SUGAR",
           "WATER", "WRONG", "YELLOW", "atom", "card", "cob", "cross", "dashed", "dot", "drawn", "figure", "flat", "graph", "heap", "hip", "honeys", "hook", "label",
           "lemon", "lines", "math", "mole", "mould", "named", "np", "page", "panel", "ring", "rows", "sack", "sk", "spot", "tens", "tint", "tomato", "way", "words"]
