"""Shared by the figures of E3, Chapter 7: words, frames and graphs, arrows with half a head, chains of fatty acids with their bends at
the double bonds, bottles, the model of an oil with a guard, and the numbers of the data set cottonseed-45-days."""

import csv
import math

import numpy as np
from _e3 import AIR, COMPUTED, FAT, FAT_LIGHT, GREY, INK, MEASURED, STRUT, WATER, page, tint, words

from chb import molecule as mole
from chb.figlib import BACK, FULL, MARK, figure, molecules
from chb.figlib import physics as ph
from chb.figlib.tikz import FILL

W = 2.54 * FULL                                           # the width of the page in centimetres
RAD, GUARD, OXY, LATE, WRONG = "#B91C1C", "#15803D", "#B91C1C", "#7C3AED", "#B91C1C"
KP, OIL, KT, KINH, N = 62.0, 2.15, 8.8e6, 3.5e6, 2        # methyl linoleate at 30 degrees Celsius, L/(mol s); the oil in mol/L; vitamin E
RI = 2e-9                                                 # the starts of the model oil in mol/(L s)
H = math.sqrt(3) / 2


# ------------------------------------------------------------------------------------------------ words and frames
def lines(c, x, y, rows, color=INK, pos="center", leading=0.42):
    """Words on more than one line, with their middle at the height y."""
    for k, t in enumerate(rows):
        words(c, x, y + leading * ((len(rows) - 1) / 2 - k), t, pos, color)


def panel(c, x0, y0, x1, y1, color=GREY, k=0.94, width=0.8):
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=tint(color, k), color=color, width=width, layer=FILL)


class Plot(ph.Frame):
    """A frame that takes a point as a pair and draws a line through points."""

    def P(self, p):
        return tuple(self(*p))

    def trace(self, xs, ys, color=INK, width=1.8, dash="solid"):
        self.c.path([tuple(q) for q in self.pts(xs, ys)], color=color, width=width, dash=dash)


def graph(c, xr, yr, box, xt, yt, x="", y="", xl=None, yl=None, down=0.8, up=0.3, grid=True):
    """A frame with axes and the names of both. xl and yl are the words at the ticks."""
    f = Plot(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl, over=0.15, grid=grid)
    x0, y0, x1, y1 = box
    if x:
        words(c, (x0 + x1) / 2, y0 - down, x)
    if y:
        words(c, x0 - 0.1, y1 + up, y, pos="above right")
    return f


def dot(c, p, kind="full", color=MEASURED, r=0.09):
    """A point: full for a measured one, open for an invented one."""
    c.circle(tuple(p), r, fill=color if kind == "full" else "white", color=color, width=1.2, layer=MARK)


def dashed(c, p, q, color=GREY, width=0.9):
    c.segment(p, q, color=color, width=width, dash="dashed")


def cross(c, x, y, r=0.2, color=WRONG, width=2.0):
    """The mark of a wrong thing."""
    c.segment((x - r, y - r), (x + r, y + r), color=color, width=width, layer=MARK)
    c.segment((x - r, y + r), (x + r, y - r), color=color, width=width, layer=MARK)


def hook(c, x, y, r=0.24, color=GUARD, width=2.0):
    """The mark of a right thing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=color, width=width)


# -------------------------------------------------------------------------------------------- atoms and half arrows
def atom(c, x, y, letters, color=INK, size=None):
    """The letters of an atom or a group, set as chemistry."""
    c.text((x, y), rf"$\mathrm{{{letters}}}$", pos="center", gap=0, color=color, **({"size": size} if size else {}))


def letter(c, p, name, color=OXY, r=0.2, back="white"):
    """A letter in the place of an atom that the drawing left without one. It is for an atom with a single electron, whose dot
    we set ourselves."""
    c.circle(tuple(p), r, fill=back, color=None, layer=MARK)
    atom(c, p[0], p[1], name, color)


def spin(c, x, y, r=0.07, color=RAD):
    """The single electron of a radical."""
    c.circle((x, y), r, fill=color, color=color, width=0.5, layer=MARK)


def half(c, p, q, bulge=0.4, color="accent"):
    """A curved arrow with half a head: it moves one electron. bulge is how far the curve leaves the straight way, to the left if positive."""
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    n = np.array([-d[1], d[0]]) / np.linalg.norm(d)
    m = (p + q) / 2 + 2 * bulge * n
    t = np.linspace(0, 1, 40)[:, None]
    molecules._tipped(c, (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t ** 2 * q, color, half=True)


def bent(c, p, q, bulge=0.4, color=INK, width=1.2):
    """A curved arrow for a way, not for electrons."""
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    n = np.array([-d[1], d[0]]) / np.linalg.norm(d)
    m = (p + q) / 2 + 2 * bulge * n
    t = np.linspace(0, 1, 40)[:, None]
    c.path([tuple(z) for z in (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t ** 2 * q], color=color, width=width, arrow="->")


def bond(c, p, q, order=1, gap=0.0, color=INK, width=1.1):
    """A bond between two letters, with the space gap free at both ends."""
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    for d in ((-0.05, 0.05) if order == 2 else (0.0,)):
        c.segment(tuple(p + gap * u + d * n), tuple(q - gap * u + d * n), color=color, width=width)


# ------------------------------------------------------------------------------------------------------- the chains
def flat(angles, start=(0.0, 0.0)):
    """The places 1, 2, 3 ... of a chain whose bonds have these directions in degrees."""
    out = {1: tuple(start)}
    for k, a in enumerate(angles):
        x, y = out[k + 1]
        out[k + 2] = (x + math.cos(math.radians(a)), y + math.sin(math.radians(a)))
    return out


def draw(c, smiles, xy, x, y, bond=0.6, **kw):
    """A molecule from a SMILES with atom maps and a place for each map, in bonds. (x, y) is the place of the map 1.
    Gives the drawing and the function that turns a map into a place."""
    mol = mole.read(smiles)
    mol.xy = [xy[a.map] for a in mol.atoms]
    index = {a.map: i for i, a in enumerate(mol.atoms)}
    first = np.subtract(mol.xy[0], xy[1])
    d = molecules.skeletal(c, mol, at=tuple(np.array([x, y], float) + bond * first), bond=bond, **kw)
    return d, lambda k: d.at[index[k]]


# The directions of the 17 bonds C1-C2, C2-C3 ... of three acids. At a double bond both chains lie on one side, so the chain bends.
BENDS = {
    "oleic": [0, -60, 0, -60, 0, -60, 0, -60, 0, 60, 0, 60, 0, 60, 0, 60, 0],
    "linoleic": [-30, -90, -30, -90, -30, -90, -30, -90, -30, 30, -30, 30, 90, 30, 90, 30, 90],
    "linolenic": [-30, -90, -30, -90, -30, -90, -30, -90, -30, 30, -30, 30, 90, 30, -30, -90, -30],
}
DOUBLE = {"oleic": (9,), "linoleic": (9, 12), "linolenic": (9, 12, 15)}


def fatty(c, name, x, y, size=0.32, **kw):
    """A fatty acid with 18 carbon atoms, C1 at (x, y). Gives the drawing and its places by the number of the carbon atom."""
    turns = BENDS[name]
    xy = flat(turns)
    a = turns[0]
    xy[19] = (math.cos(math.radians(a + 120)), math.sin(math.radians(a + 120)))
    xy[20] = (math.cos(math.radians(a - 120)), math.sin(math.radians(a - 120)))
    smiles = "[C:1](=[O:19])([OH:20])" + "".join(
        f"[{'CH3' if k == 18 else 'CH' if k in DOUBLE[name] or k - 1 in DOUBLE[name] else 'CH2'}:{k}]" + ("=" if k in DOUBLE[name] else "") for k in range(2, 19))
    return draw(c, smiles, xy, x, y, bond=size, **kw)


def patch(c, p, color=FAT, r=0.24, k=0.55):
    """A light patch behind an atom."""
    c.circle(tuple(p), r, fill=tint(color, k), color=None, layer=BACK)


def chain(c, x, y, n=7, step=0.26, color=FAT, width=2.0):
    """A chain as a sign: a zigzag from left to right that starts at (x, y)."""
    pts = [(x + step * k, y + (0.13 if k % 2 else 0.0)) for k in range(n)]
    c.path(pts, color=color, width=width)
    return pts


# -------------------------------------------------------------------------------------------------- bottles and packs
def bottle(c, x, y, h=2.6, w=1.0, full=1.0, color=GREY, glass=None, oil=None, cap=GREY, width=1.2):
    """A bottle that stands on y with its middle at x. full is the part of the body with oil."""
    b, neck = 0.68 * h, 0.17 * w
    body = [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + b), (x + neck, y + 0.84 * h), (x + neck, y + h), (x - neck, y + h), (x - neck, y + 0.84 * h), (x - w / 2, y + b)]
    if glass:
        c.polygon(body, fill=glass, color=None, layer=BACK)
    if full >= 1:
        level = y + 0.9 * h
        c.polygon([(x - w / 2 + 0.05, y + 0.05), (x + w / 2 - 0.05, y + 0.05), (x + w / 2 - 0.05, y + b), (x + neck - 0.04, y + 0.84 * h), (x + neck - 0.04, level),
                   (x - neck + 0.04, level), (x - neck + 0.04, y + 0.84 * h), (x - w / 2 + 0.05, y + b)], fill=oil or FAT_LIGHT, color=None, layer=FILL)
    elif full > 0:
        c.polygon([(x - w / 2 + 0.05, y + 0.05), (x + w / 2 - 0.05, y + 0.05), (x + w / 2 - 0.05, y + full * b), (x - w / 2 + 0.05, y + full * b)], fill=oil or FAT_LIGHT, color=None, layer=FILL)
    c.polygon(body, color=color, width=width)
    c.polygon([(x - 1.35 * neck, y + h), (x + 1.35 * neck, y + h), (x + 1.35 * neck, y + 1.08 * h), (x - 1.35 * neck, y + 1.08 * h)], fill=cap, color=cap, width=0.8)


def oxygen(c, x, y, r=0.11, turn=20.0, color=OXY):
    """A molecule of oxygen: two balls that touch."""
    a = math.radians(turn)
    for s in (-1, 1):
        c.circle((x + 0.8 * s * r * math.cos(a), y + 0.8 * s * r * math.sin(a)), r, fill=tint(color, 0.55), color=color, width=0.9)


def nitrogen(c, x, y, r=0.11, turn=20.0):
    oxygen(c, x, y, r, turn, "#1D4ED8")


# ------------------------------------------------------------------------------------------------------- the numbers
def oil(guard, hours=700.0, dt=0.1):
    """[(hour, hydroperoxide in mmol/L)] of the model oil with this much guard at the start in mol/L. The starts are steady, and the
    peroxyl radicals are as many as the balance of starts and stops says."""
    a, p, out = guard, 0.0, []

    def rates(a):
        b = N * KINH * max(a, 0.0)
        r = 2 * RI / (b + math.sqrt(b * b + 4 * KT * RI))
        return KP * OIL * r + KINH * max(a, 0.0) * r, -KINH * max(a, 0.0) * r
    for k in range(round(hours / dt) + 1):
        if k % round(2 / dt) == 0:
            out.append((k * dt, 1000 * p))
        s = 3600 * dt
        _, a1 = rates(a)
        p2, a2 = rates(a + a1 * s / 2)
        p, a = p + p2 * s, max(a + a2 * s, 0.0)
    return out


def lag(guard):
    """The lag of the law in hours."""
    return N * guard / RI / 3600


assert [round(lag(a)) for a in (0.0005, 0.001, 0.002)] == [139, 278, 556]


def knee(x, at, quiet, steep, soft):
    """A curve that is quiet, turns at `at` and is steep: the two slopes and the softness of the knee."""
    return quiet * x + (steep - quiet) * soft * math.log(1 + math.exp((x - at) / soft)) - (steep - quiet) * soft * math.log(1 + math.exp(-at / soft))


def ages(until=10.0, dt=0.01):
    """The model of an oil that gets older: [(time, hydroperoxide, aldehydes)] in parts of one. Fresh oil and hydroperoxide make
    hydroperoxide, and hydroperoxide breaks to aldehydes."""
    f, p, a, out = 1.0, 0.01, 0.0, []
    for k in range(round(until / dt) + 1):
        out.append((k * dt, p, a))
        make, lose = 1.9 * f * p, 0.42 * p
        f, p, a = f - make * dt, p + (make - lose) * dt, a + lose * dt
    return out


def table(name):
    """The rows of a table of the data set as dictionaries of numbers."""
    def number(t):
        try:
            return float(t)
        except ValueError:
            return t
    with open(f"data/E3/cottonseed-45-days/extract/{name}.csv", newline="", encoding="utf-8") as f:
        return [{k: number(v) for k, v in r.items()} for r in csv.DictReader(f)]


__all__ = ["AIR", "BACK", "COMPUTED", "FAT", "FAT_LIGHT", "FILL", "FULL", "GREY", "GUARD", "H", "INK", "LATE", "MARK", "MEASURED", "OXY", "RAD", "STRUT",
           "W", "WATER", "WRONG", "ages", "atom", "bent", "bond", "bottle", "chain", "cross", "dashed", "dot", "draw", "fatty", "figure", "flat", "graph",
           "half", "hook", "knee", "lag", "letter", "lines", "math", "molecules", "nitrogen", "oil", "oxygen", "page", "panel", "patch", "spin", "table", "tint", "words"]
