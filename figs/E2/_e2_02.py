"""Shared by the figures of E2, Chapter 2: the numbers of the chapter from its two data sets, rooms with counted dots, a scale of
powers of ten, molecules as skeletal formulas, and a few small drawings.

The substance that a figure follows is a red dot. A number that a figure prints comes from `kaw`, `kow` or `koc`, so it is the
number of the text.
"""

import csv
import math
from pathlib import Path

import numpy as np
from _e2_01 import (
    AIR,
    BACK,
    BLUE,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SOIL,
    STUFF,
    WATER,
    Plot,
    card,
    drop,
    figure,
    fish,
    flow,
    ground,
    house,
    lines,
    number,
    page,
    sign,
    store,
    tint,
    way,
    words,
)
from chb.figlib import molecules

DATA = Path(__file__).resolve().parents[2] / "data"
RT = 8.314 * 298.15                       # J/mol
OIL = "#D9A441"                           # a layer of octanol or of fat
SKY = tint(AIR, 0.86)
WET = tint(BLUE, 0.45)


def rows(path):
    with open(DATA / path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


HENRY = {r["substance"]: float(r["hcp_mol_per_m3_Pa"]) for r in rows("E2/henry-constants/extract/henry.csv")}
FORMULA = {r["substance"]: r["formula"] for r in rows("E2/henry-constants/extract/henry.csv")}
FAT = {r["substance"]: r for r in rows("E2/ddt-numbers/extract/fat-and-soil.csv")}
KAW_DDT = 3.4e-4                          # from the volatility in the profile of the ATSDR, as in ex:mvl-small-world


def kaw(name):
    return 1 / (HENRY[name] * RT)


def kow(name):
    return 10 ** float(FAT[name]["log_kow"])


def koc(name):
    """The value of the text: one value where the profile gives one, and the middle of the logarithms for benzene."""
    return 10 ** ((float(FAT[name]["log_koc_low"]) + float(FAT[name]["log_koc_high"])) / 2)


def small_world(k_aw, k_d):
    """The three shares in the small world: air, water, soil."""
    parts = np.array([k_aw * 1e9, 7e6, k_d * 1e-3 * 6.75e7])
    return parts / parts.sum()


# ------------------------------------------------------------------------------------------------ rooms and dots
def room(c, x0, y0, x1, y1, fill, color=INK, width=1.0):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, layer=FILL)


def spread(n, x0, y0, x1, y1, seed=1, far=0.3):
    """n places in a frame that stay apart from each other: the best of many tries."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        tries = rng.uniform((x0, y0), (x1, y1), (400, 2))
        if out:
            near = np.min(np.linalg.norm(tries[:, None, :] - np.array(out)[None], axis=2), axis=1)
            good = tries[near > far]
            tries = good if len(good) else tries[[int(np.argmax(near))]]
        out.append(tries[0])
    return out


def dots(c, places, r=2.4, color=STUFF, hollow=False):
    for p in places:
        c.point(tuple(p), color=color, r=r, hollow=hollow)


def bottle(c, x, y, w, h, level, cap=True, water=WET, air=SKY, neck=0.36):
    """A bottle that stands on (x, y), w wide and h high to its shoulder. level is the share of h that is water. Gives the
    height of the water."""
    s = 0.24 * h
    k = neck * w / 2
    side = [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x + k, y + h + s), (x + k, y + h + 1.7 * s), (x - k, y + h + 1.7 * s), (x - k, y + h + s), (x - w / 2, y + h)]
    c.polygon(side, fill=air, color=None, layer=FILL)
    top = y + level * h
    if level >= 1:
        c.polygon(side, fill=water, color=None, layer=FILL)
    elif level > 0:
        c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, top), (x - w / 2, top)], fill=water, color=None, layer=FILL)
        c.segment((x - w / 2, top), (x + w / 2, top), color=WATER, width=1.1)
    c.path(side, closed=True, color=INK, width=1.6)
    if cap:
        c.rounded_rect(x - k - 0.07, y + h + 1.45 * s, x + k + 0.07, y + h + 2.05 * s, 0.05, color=INK, fill="#6B7280", width=0.8)
    return top


def bubble(c, x0, y0, x1, y1, text, step=0.42, size=FINE, **kw):
    """A card with lines of words in its middle."""
    card(c, x0, y0, x1, y1, **kw)
    text = [text] if isinstance(text, str) else text
    for k, t in enumerate(text):
        words(c, (x0 + x1) / 2, (y0 + y1) / 2 + step * ((len(text) - 1) / 2 - k), t, size=size)


# ------------------------------------------------------------------------------------------------ a scale of powers of ten
def ten(k):
    return rf"$10^{{{k}}}$" if k else "1"


class Ladder:
    """A level scale from 10^lo to 10^hi between x0 and x1, at the height y."""

    def __init__(self, c, x0, x1, y, lo, hi):
        self.c, self.x0, self.x1, self.y, self.lo, self.hi = c, x0, x1, y, lo, hi

    def x(self, value):
        return self.x0 + (math.log10(value) - self.lo) / (self.hi - self.lo) * (self.x1 - self.x0)

    def axis(self, step=1, label="", top=None, plain=False):
        c = self.c
        c.segment((self.x0, self.y), (self.x1, self.y), color=INK, width=0.9)
        for k in range(math.ceil(self.lo), math.floor(self.hi) + 1, step):
            x = self.x(10.0**k)
            if top:
                c.segment((x, self.y), (x, top), color=tint(GREY, 0.7), width=0.5, layer=BACK)
            c.segment((x, self.y - 0.09), (x, self.y), color=INK, width=0.7)
            words(c, x, self.y - 0.34, (f"{10**k:,}" if k > 3 else str(10**k)) if plain else ten(k), size=FINE)
        if label:
            words(c, (self.x0 + self.x1) / 2, self.y - 0.82, label)


# ------------------------------------------------------------------------------------------------ molecules and small drawings
def formula(c, name, x, y, bond=0.55, turn=0.0, **kw):
    """The skeletal formula of structures/name.yaml with the middle of its atoms at (x, y), turned by turn degrees. Gives what
    was drawn."""
    mol = molecules.structure(f"structures/{name}.yaml")
    a = math.radians(turn)
    mol.xy = [(u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a)) for u, v in mol.xy]
    p = np.array(mol.xy, float)
    mid = (p.max(axis=0) + p.min(axis=0)) / 2
    return molecules.skeletal(c, mol, at=np.array((x, y)) + bond * (p[0] - mid), bond=bond, **kw)


def penguin(c, x, y, s=1.0):
    """A penguin that stands on (x, y) and looks to the left, 2 s high."""
    c.polygon([(x - 0.32 * s, y), (x - 0.02 * s, y), (x - 0.1 * s, y + 0.14 * s)], fill="#F59E0B", color=INK, width=0.6)
    c.polygon([(x + 0.02 * s, y), (x + 0.32 * s, y), (x + 0.2 * s, y + 0.14 * s)], fill="#F59E0B", color=INK, width=0.6)
    a = np.linspace(0, 2 * math.pi, 60)
    egg = lambda w, h, dx, dy: [(x + dx * s + w * s * math.cos(t) * (1 - 0.22 * math.sin(t)), y + dy * s + h * s * math.sin(t)) for t in a]
    c.polygon(egg(0.47, 0.72, 0.03, 0.8), fill="#1F2937", color=INK, width=0.9)
    c.polygon(egg(0.34, 0.6, -0.1, 0.72), fill="white", color=None)
    c.polygon([(x + 0.3 * s, y + 1.15 * s), (x + 0.6 * s, y + 0.55 * s), (x + 0.5 * s, y + 0.42 * s), (x + 0.24 * s, y + 0.75 * s)], fill="#374151", color=INK, width=0.7)
    c.circle((x - 0.02 * s, y + 1.62 * s), 0.29 * s, fill="#1F2937", color=INK, width=0.9)
    c.polygon([(x - 0.27 * s, y + 1.68 * s), (x - 0.56 * s, y + 1.58 * s), (x - 0.27 * s, y + 1.54 * s)], fill="#F59E0B", color=INK, width=0.6)
    c.circle((x - 0.11 * s, y + 1.68 * s), 0.07 * s, fill="white", color=None)
    c.point((x - 0.12 * s, y + 1.68 * s), color=INK, r=0.8)


def clock(c, x, y, r=0.5, hours=(60, -30)):
    c.circle((x, y), r, color=INK, fill="white", width=1.4)
    for k in range(12):
        a = math.radians(30 * k)
        c.segment((x + 0.84 * r * math.cos(a), y + 0.84 * r * math.sin(a)), (x + 0.96 * r * math.cos(a), y + 0.96 * r * math.sin(a)), color=INK, width=0.8)
    for long, deg in zip((0.72, 0.48), hours, strict=True):
        a = math.radians(deg)
        c.segment((x, y), (x + long * r * math.cos(a), y + long * r * math.sin(a)), color=INK, width=1.3)


def flake(c, x, y, r=0.2, color=WATER):
    for k in range(3):
        a = math.radians(60 * k + 30)
        c.segment((x - r * math.cos(a), y - r * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a)), color=color, width=0.9)


def sun(c, x, y, r=0.4):
    c.circle((x, y), r, color="#B45309", fill="#FCD34D", width=1.0)
    for k in range(10):
        a = math.radians(36 * k)
        c.segment((x + 1.25 * r * math.cos(a), y + 1.25 * r * math.sin(a)), (x + 1.6 * r * math.cos(a), y + 1.6 * r * math.sin(a)), color="#B45309", width=1.1)


def cloud(c, x, y, r=0.8, color=AIR):
    sign(c, "air", x, y, r, color)


def person(c, x, y, s=1.0, color=INK):
    """A figure of lines that stands on (x, y), 1.6 s high."""
    c.circle((x, y + 1.42 * s), 0.18 * s, color=color, fill="white", width=1.2)
    c.segment((x, y + 1.24 * s), (x, y + 0.6 * s), color=color, width=1.4)
    for a, b, p in ((-0.25, 0, 0.6), (0.25, 0, 0.6), (-0.34, 0.75, 1.1), (0.34, 0.75, 1.1)):
        c.segment((x, y + p * s), (x + a * s, y + b * s), color=color, width=1.4)


__all__ = ["AIR", "BACK", "BLUE", "COMPUTED", "FAT", "FILL", "FINE", "FORMULA", "FULL", "GREY", "HENRY", "INK", "KAW_DDT", "LIFE", "OIL", "RT", "SKY",
           "SOIL", "STUFF", "WATER", "WET", "Ladder", "Plot", "bottle", "bubble", "card", "clock", "cloud", "dots", "drop", "figure", "fish", "flake",
           "flow", "formula", "ground", "house", "kaw", "koc", "kow", "lines", "math", "np", "number", "page", "penguin", "person", "room", "rows",
           "sign", "small_world", "spread", "store", "sun", "ten", "tint", "way", "words"]
