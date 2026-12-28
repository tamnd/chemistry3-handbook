"""Shared by the figures of E3, Chapter 8: the colours of the pigments, the haem from the side with its guest, cups, slabs of meat,
the forms of an anthocyanin, and the numbers of red-cabbage-ten-days, red-layer and myoglobin 1MBO."""

import csv
import sys
from pathlib import Path

import numpy as np
from _e3 import FILL as FILLS
from _e3 import INVENTED, coil, drop, hexagon
from _e3_07 import (BACK, COMPUTED, FAT, FAT_LIGHT, FILL, FULL, GREY, GUARD, INK, MARK, MEASURED, OXY, W, WATER, WRONG, atom, bent, bond, chain, cross, dashed, dot,
                    draw, figure, graph, hook, letter, lines, math, molecules, oxygen, page, panel, tint, words)

from chb import molecule as mole

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "figs" / "B1"))

PURPLE, BRIGHT, BROWN, PINK = "#74294F", "#CF2030", "#7C5237", "#EE9CA4"        # the four colours of meat
GREEN, OLIVE = "#2E8B3D", "#85802F"
ORANGE, TOMATO, BEET = "#E8790C", "#D93A1E", "#A3155B"
IRON, NITRO, MAGNES = "#C2410C", "#1D4ED8", "#0F766E"
CABBAGE = {1: "#D7263D", 2: "#D7263D", 3: "#E67AA0", 4: "#8F5BA6", 5: "#8F5BA6", 6: "#8F5BA6", 7: "#3A6DB5", 8: "#3A6DB5", 9: "#3C9A72", 10: "#3C9A72",
           11: "#3C9A72", 12: "#DCC233"}
RED, VIOLET, BLUE, SEA, YELLOW = CABBAGE[1], CABBAGE[5], CABBAGE[7], CABBAGE[10], CABBAGE[12]


def swatch(c, x, y, color, w=0.9, h=0.5):
    """A field of one colour with its middle at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, fill=color, color=GREY, width=0.6, layer=FILL)


def field(c, x0, y0, x1, y1, fill=None, color=None, width=0.9):
    """A plain rectangle."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, layer=FILL if fill else MARK)


def side(c, x, y, s=1.0, guest=None, charge="", names=True):
    """The haem from the side: a line for the ring, the iron, the histidine of the chain below, and above it nobody, O2, H2O or NO."""
    fe = (x, y - (0.24 * s if guest is None else 0.0))
    c.segment((x - 1.15 * s, y), (x + 1.15 * s, y), color="#9F1239", width=3.0)
    ring = [(x + 0.3 * s * math.sin(t), fe[1] - 1.1 * s + 0.3 * s * math.cos(t)) for t in (2 * math.pi * k / 5 for k in range(5))]
    c.segment(fe, ring[0], color=INK, width=1.4)
    c.polygon(ring, color=INK, width=1.3, fill="white")
    c.circle(ring[0], 0.1 * s, fill=NITRO, color=None, layer=MARK)
    if guest:
        a = (x, y + 0.72 * s)
        b = (x + 0.42 * s, y + 1.02 * s)
        c.segment(fe, a, color=INK, width=1.4)
        if guest == "H2O":
            for q in ((x - 0.33 * s, a[1] + 0.25 * s), (x + 0.33 * s, a[1] + 0.25 * s)):
                c.segment(a, q, color=INK, width=1.4)
                c.circle(q, 0.11 * s, fill="white", color=GREY, width=0.9, layer=MARK)
            c.circle(a, 0.18 * s, fill=tint(WATER, 0.35), color=WATER, width=0.9, layer=MARK)
        else:
            c.segment(a, b, color=INK, width=1.8)
            c.circle(a, 0.18 * s, fill=tint(OXY, 0.35) if guest == "O2" else tint(NITRO, 0.35), color=OXY if guest == "O2" else NITRO, width=0.9, layer=MARK)
            c.circle(b, 0.18 * s, fill=tint(OXY, 0.35), color=OXY, width=0.9, layer=MARK)
    c.circle(fe, 0.26 * s, fill=tint(IRON, 0.25), color=IRON, width=0.9, layer=MARK)
    if names:
        words(c, x - 0.95 * s, y - 0.42 * s, "Fe" + (rf"$^{{{charge}}}$" if charge else ""), color=IRON)
        words(c, x + 0.42 * s, fe[1] - 1.15 * s, "His", pos="right", color="mutedtext")
    return fe


def slab(c, x0, y0, x1, y1, color, fat=True):
    """A slice of meat: a field with a rim of fat above."""
    c.rounded_rect(x0, y0, x1, y1, 0.3, fill=color, color=INK, width=0.9, layer=FILL)
    if fat:
        c.rounded_rect(x0, y1 - 0.02, x1, y1 + 0.26, 0.13, fill="#FBF1DC", color=INK, width=0.8, layer=FILL)


def cup(c, x, y, w=1.1, h=1.5, color=None, level=0.7, edge=GREY):
    """A clear cup that stands on y with its middle at x."""
    a, b = 0.38 * w, 0.5 * w
    if color:
        t = a + (b - a) * level
        c.polygon([(x - a + 0.03, y + 0.03), (x + a - 0.03, y + 0.03), (x + t - 0.03, y + level * h), (x - t + 0.03, y + level * h)], fill=color, color=None, layer=FILL)
    c.path([(x - b, y + h), (x - a, y), (x + a, y), (x + b, y + h)], color=edge, width=1.4)


def table(folder, name):
    """The rows of a table of the data set as dictionaries. An empty cell is None."""
    def number(t):
        try:
            return float(t)
        except ValueError:
            return t or None
    with open(ROOT / "data" / "E3" / folder / "extract" / f"{name}.csv", newline="", encoding="utf-8") as f:
        return [{k: number(v) for k, v in r.items()} for r in csv.DictReader(f)]


def spectra(names):
    """The measured coefficients of P5 on their wavelengths."""
    with open(ROOT / "data" / "P5" / "carrot-and-leaf" / "extract" / "coefficients.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return [float(r["wavelength_nm"]) for r in rows], [[float(r[k]) for r in rows] for k in names]


def left(t, half):
    """The share that is left after the time t."""
    return 2 ** (-t / half)


# ------------------------------------------------------------------------------------- the forms of an anthocyanin
S = {1: (0.864, -2.0), 2: (1.730, -2.5), 3: (2.596, -2.0), 4: (2.596, -1.0), 5: (1.730, -0.5), 6: (0.864, -1.0), 7: (-0.002, -0.5), 8: (-0.868, -1.0),
     9: (-1.734, -0.5), 10: (-2.6, -1.0), 11: (-3.466, -0.5), 12: (-3.466, 0.5), 13: (-2.6, 1.0), 14: (-1.734, 0.5), 15: (-0.868, 1.0), 16: (-0.002, 0.5),
     17: (0.864, 1.0), 18: (-2.6, 2.0), 19: (-4.332, -1.0), 20: (3.462, -0.5), 21: (3.462, -2.5), 22: (2.1, 1.6), 23: (0.82, 0.08)}
RINGB = "[CH:1]1=[CH:2][C:3]([OH:21])=[C:4]([OH:20])[CH:5]=[C:6]1"
FORMS = {
    "red": RINGB + "[C:7]2=[O+:8][C:9]3=[CH:10][C:11]([OH:19])=[CH:12][C:13]([OH:18])=[C:14]3[CH:15]=[C:16]2[O:17][CH3:22]",
    "blue": RINGB + "[C:7]2=[C:16]([O:17][CH3:22])[CH:15]=[C:14]3[C:13]([OH:18])=[CH:12][C:11](=[O:19])[CH:10]=[C:9]3[O:8]2",
    "pale": RINGB + "[C:7]2([OH:23])[O:8][C:9]3=[CH:10][C:11]([OH:19])=[CH:12][C:13]([OH:18])=[C:14]3[CH:15]=[C:16]2[O:17][CH3:22]",
    "open": RINGB + "[C:7](=[O:23])[C:16]([O:17][CH3:22])=[CH:15][C:14]3=[C:9]([OH:8])[CH:10]=[C:11]([OH:19])[CH:12]=[C:13]3[OH:18]",
}
OPEN = {**S, 8: (-1.0, -1.1), 16: (0.0, 0.5), 17: (0.3, -0.45), 22: (0.75, -1.65), 7: (0.866, 1.0), 23: (0.866, 2.0), 6: (1.732, 0.5), 5: (2.598, 1.0), 4: (3.464, 0.5), 3: (3.464, -0.5),
        2: (2.598, -1.0), 1: (1.732, -0.5), 20: (4.33, 1.0), 21: (4.33, -1.0)}


def pigment(c, form, x, y, size=0.4, **kw):
    """A form of cyanidin with a sugar, with the middle of the picture near (x, y). Gives the function from a number to a place."""
    xy = OPEN if form == "open" else S
    d, at = draw(c, FORMS[form], xy, x + size * (xy[1][0] + (0.0 if form == "open" else 0.45)), y + size * (xy[1][1] + (0.0 if form == "open" else 0.3)), bond=size, **kw)
    p = at(22)
    c.circle(p, 0.25, fill="white", color=None, layer=MARK)
    words(c, p[0] + 0.05, p[1], "Glc", color="#B45309", size="footnotesize")
    return at


def record(name):
    """A molecule from its record, with its published layout."""
    import yaml
    with open(ROOT / "structures" / f"{name}.yaml", encoding="utf-8") as f:
        rec = yaml.safe_load(f)
    mol = mole.read(rec["smiles"])
    mol.xy = [tuple(p) for p in rec["layout"]["xy"]]
    return mol


# The core of a betalain, built from the angles: a benzene ring, a ring of five with the charged nitrogen, an open bridge, and a ring of six
BETA = "[CH:1]1=[C:2]([OH:20])[C:3]([OH:21])=[CH:4][C:5]2=[C:6]1[N+:7](=[CH:10][CH:11]=[C:12]3[CH2:13][CH:14]([C:22](=[O:23])[OH:24])[NH:15][C:16]([C:25](=[O:26])[OH:27])=[CH:17]3)[CH:8]([C:28](=[O:29])[OH:30])[CH2:9]2"


def beta_places():
    turn = math.radians(42)

    def spin(x, y):
        return x * math.cos(turn) - y * math.sin(turn), x * math.sin(turn) + y * math.cos(turn)

    def go(p, deg, r=1.0):
        return p[0] + r * math.cos(math.radians(deg)), p[1] + r * math.sin(math.radians(deg))
    six = {6: -30, 5: 30, 4: 90, 3: 150, 2: 210, 1: 270}
    xy = {k: spin(*go((0, 0), d)) for k, d in six.items()}
    xy.update({7: spin(1.817, -0.809), 8: spin(2.405, 0), 9: spin(1.817, 0.809), 20: go(spin(*go((0, 0), 210)), 252), 21: go(spin(*go((0, 0), 150)), 192)})
    xy[28] = go(xy[8], 42)
    xy[29], xy[30] = go(xy[28], 102), go(xy[28], -18)
    xy[10] = go(xy[7], -30)
    xy[11] = go(xy[10], 30)
    xy[12] = go(xy[11], -30)
    mid = go(xy[12], -30)
    for k, d in ((13, 90), (14, 30), (15, -30), (16, -90), (17, -150)):
        xy[k] = go(mid, d)
    xy[22] = go(xy[14], 30)
    xy[23], xy[24] = go(xy[22], 90), go(xy[22], -30)
    xy[25] = go(xy[16], -90)
    xy[26], xy[27] = go(xy[25], -150), go(xy[25], -30)
    return xy


def tone(k):
    """The colour of the field k of the strip on the card, 1 to 7."""
    return (RED, CABBAGE[3], VIOLET, BLUE, "#2F8DA3", SEA, YELLOW)[k - 1]


__all__ = ["BACK", "BEET", "BETA", "BLUE", "BRIGHT", "BROWN", "CABBAGE", "COMPUTED", "FAT", "FAT_LIGHT", "FILL", "FILLS", "FORMS", "FULL", "GREEN", "GREY", "GUARD", "INK", "INVENTED",
           "IRON", "MAGNES", "MARK", "MEASURED", "NITRO", "OLIVE", "ORANGE", "OXY", "PINK", "PURPLE", "RED", "ROOT", "SEA", "TOMATO", "VIOLET", "W", "WATER", "WRONG", "YELLOW",
           "atom", "bent", "beta_places", "bond", "chain", "coil", "cross", "cup", "dashed", "dot", "draw", "drop", "field", "figure", "graph", "hexagon", "hook", "left", "letter", "lines", "math",
           "molecules", "np", "oxygen", "page", "panel", "pigment", "record", "side", "slab", "spectra", "swatch", "table", "tint", "tone", "words"]
