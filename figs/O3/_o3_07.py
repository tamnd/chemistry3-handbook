"""Shared by the figures of O3, Chapter 7: the names of the guests, graphs in centimetres with a line and its band, and the ring with its
guest and its side group.

    f = graph(c, (1.2, 1.0, 8.0, 6.0), (-0.4, 0.9), (-1, 2.3), SIGMA_NAME, RATE_NAME, xticks, yticks)
    line(c, f, slope, height, -0.4, 0.9)
    d, at = ring(c, "ester", 3.0, 2.0, para="NO2")          # the ring lies on its side: the side group to the right
    d, at = ring(c, "acid", 3.0, 2.0, meta="Cl", up=True)   # the side group above, the para guest below

The measured numbers come from `_o3_numbers`, the second and the third ruler from the tables of the text. Points of a graph are full when
somebody measured them for this line, and open when the caption gives them another meaning.
"""

import copy
import math

import numpy as np
from _o3 import CENTRE, GREY, IN, OUT, POINT, POOR, RICH, STRUT, model, page, tint
from _o3_numbers import BENZYL, ESTERS_ORTHO, IN_ACETONE_25, IN_ACID_100, IN_ETHANOL_25, RHO, SIGMA, SIGMA_OTHER, fit, nine, sigma

from chb import mechanism as mech
from chb import molecule as mole
from chb.figlib import figure, molecules
from chb.figlib import physics as pl
from chb.figlib.tikz import FILL, Canvas

FULL = 5.3
PULL, PUSH = POOR, RICH                                   # a guest that pulls, a guest that pushes
META, PARA = "#4C5FA8", "#B45309"
lg = math.log10
SIGMA_NAME = r"$\sigma$"
RATE_NAME = r"$\lg(k/k_0)$"

# the second ruler (meta, para) and the third one (para) of Section 7.3
PLUS = {"NH2": (-0.16, -1.3), "OCH3": (0.05, -0.78), "CH3": (-0.07, -0.31), "F": (0.35, -0.07), "Cl": (0.40, 0.11), "Br": (0.41, 0.15),
        "CF3": (0.52, 0.61), "CN": (0.56, 0.66), "NO2": (0.67, 0.79), "H": (0.0, 0.0)}
MINUS = {"Cl": 0.25, "CN": 0.88, "NO2": 1.23}
PHENOLS = {("", "H"): 9.994, ("m", "OCH3"): 9.652, ("m", "Cl"): 9.119, ("m", "Br"): 9.031, ("m", "CN"): 8.608, ("m", "NO2"): 8.36,
           ("p", "Cl"): 9.42, ("p", "CN"): 7.967, ("p", "NO2"): 7.156}
# the model of eight chlorides of the problem
EIGHT = {("m", "CH3"): 0.25, ("m", "OCH3"): -0.20, ("m", "Cl"): -1.17, ("m", "NO2"): -2.03, ("p", "OCH3"): 2.38, ("p", "CH3"): 0.90,
         ("p", "Cl"): -0.37, ("p", "CF3"): -1.78}


# ---------------------------------------------------------------------------------------------- words
def say(c, x, y, words, colour="ink", pos="center", **kw):
    c.text((x, y), words if words.startswith("$") else STRUT + words, color=colour, pos=pos, gap=kw.pop("gap", 0), **kw)


def formula(guest):
    out, k = "", 0
    while k < len(guest):
        ch = guest[k]
        out += f"_{{{ch}}}" if ch.isdigit() else ch
        k += 1
    return r"$\mathrm{" + out + "}$"


def name(place, guest):
    """The words for a guest in its place, as in the text: p-NO2."""
    return "none" if guest == "H" else rf"\textit{{{place}}}-{formula(guest)}" if place else formula(guest)


def card(c, x0, y0, x1, y1, colour=GREY, fill="white", width=0.8, r=0.12, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=colour, width=width, layer=FILL, dash=dash)


def letter(c, x, y, t, colour="ink"):
    c.circle((x, y), 0.24, color=colour, width=0.9, fill="white")
    c.text((x, y), r"\textbf{" + t + "}", color=colour)


# ---------------------------------------------------------------------------------------------- graphs
def num(v, digits=1):
    return "$0$" if abs(v) < 1e-9 else f"${v:.{digits}f}$"


def graph(c, box, xr, yr, x, y, xticks, yticks, xd=1, yd=1, grid=True, xl=None, yl=None, low=0.78, xpos=None):
    """A frame of a graph. x and y are the names of the axes: the first one stands under the axis, the second one over its top."""
    f = pl.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xticks, yticks=yticks, xticklabels=xl or [num(v, xd) for v in xticks],
           yticklabels=yl or [num(v, yd) for v in yticks], grid=grid, over=0.2)
    if x:
        say(c, (box[0] + box[2]) / 2 if xpos is None else xpos, box[1] - low, x)
    if y:
        say(c, box[0] - 0.1, box[3] + 0.45, y, pos="right")
    return f


def line(c, f, slope, height, x0, x1, colour="accent", width=1.4, dash="solid"):
    c.segment(tuple(f(x0, height + slope * x0)), tuple(f(x1, height + slope * x1)), color=colour, width=width, dash=dash)




def band(c, f, points, x0, x1, t, n=50):
    """The band in which the line itself lies with 95 %: t is Student's factor for the free points."""
    b, _, a, _ = fit(points)
    k = len(points)
    mx = sum(p[0] for p in points) / k
    sxx = sum((p[0] - mx) ** 2 for p in points)
    s = math.sqrt(sum((q - a - b * p) ** 2 for p, q in points) / (k - 2))
    xs = np.linspace(x0, x1, n)
    e = t * s * np.sqrt(1 / k + (xs - mx) ** 2 / sxx)
    up = [tuple(f(x, a + b * x + d)) for x, d in zip(xs, e, strict=True)]
    down = [tuple(f(x, a + b * x - d)) for x, d in zip(xs, e, strict=True)]
    c.path(up + down[::-1], color=None, fill=tint(GREY, 0.82), closed=True, layer=FILL)


def dot(c, f, x, y, words="", pos="right", colour=POINT, hollow=False, r=0.085, gap=4, square=False):
    p = tuple(f(x, y))
    if square:
        c.polygon([(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)],
                  fill="white" if hollow else colour, color=colour, width=0.9)
    else:
        c.circle(p, r, fill="white" if hollow else colour, color=colour, width=1.0)
    if words:
        c.text(p, words, pos=pos, color="ink", gap=gap)
    return p


def esters():
    """The nine esters: (place, guest, sigma from the acids, lg(k/k0))."""
    return [(p, g, s, lg(k / 81.7)) for p, g, s, k in nine()]


NINE = [(s, y) for *_, s, y in esters()]
RHO_NINE, _, HEIGHT_NINE, _ = fit(NINE)
assert round(RHO_NINE, 2) == 2.48 and round(HEIGHT_NINE, 2) == 0.07


def relative(table, column=None):
    """(place, guest, sigma, lg(k/k0)) of a table of constants, without the empty cells."""
    pick = (lambda v: v) if column is None else (lambda v: v[column])
    k0 = pick(table["", "H"])
    return [(p, g, sigma(p, g), lg(pick(v) / k0)) for (p, g), v in table.items() if pick(v)]


# ---------------------------------------------------------------------------------------------- the ring
R3 = math.sqrt(3) / 2
HEX = {1: (1, 0), 2: (0.5, R3), 3: (-0.5, R3), 4: (-1, 0), 5: (-0.5, -R3), 6: (0.5, -R3)}
RING = "[cH:4]1[cH:5][cH:6][c:1]({side})[cH:2][cH:3]1"
SIDES = {  # SMILES of the side group with its numbers from 7, and the places of its atoms
    "none": ("[CH3:7]", {7: (2, 0)}),
    "ester": ("[C:7](=[O:8])[O:9][CH2:10][CH3:11]", {7: (2, 0), 8: (2.5, R3), 9: (2.5, -R3), 10: (3.5, -R3), 11: (4.0, 0)}),
    "ester-short": ("[C:7](=[O:8])[O:9][CH3:10]", {7: (2, 0), 8: (2.5, R3), 9: (2.5, -R3), 10: (3.4, -R3)}),
    "acid": ("[C:7](=[O:8])[OH:9]", {7: (2, 0), 8: (2.5, R3), 9: (2.5, -R3)}),
    "ion": ("[C:7](=[O:8])[O-:9]", {7: (2, 0), 8: (2.5, R3), 9: (2.5, -R3)}),
    "far acid": ("[CH2:12][C:7](=[O:8])[OH:9]", {12: (1.9, 0), 7: (2.4, -R3), 8: (1.9, -2 * R3), 9: (3.35, -R3)}),
    "pass": ("[C:7]([O-:8])([OH:13])[O:9][CH2:10][CH3:11]",
             {7: (2, 0), 8: (2, 1), 13: (2.0, -1), 9: (2.95, 0), 10: (3.45, -R3), 11: (4.4, -R3)}),
    "chloride": ("[CH2:7][Cl:8]", {7: (1.87, 0.5), 8: (2.74, 0)}),
    "cation": ("[CH2+:7]", {7: (2, 0)}),
    "phenol": ("[OH:7]", {7: (2, 0)}),
    "phenoxide": ("[O-:7]", {7: (2, 0)}),
    "amine": ("[NH2:7]", {7: (2, 0)}),
    "ammonium": ("[NH3+:7]", {7: (2, 0)}),
}


def _general(c, mol, xy, at, names, colours, pairs, arrows, bond, letters, h, ink, charge):
    mol = mole.read(mol) if isinstance(mol, str) else copy.deepcopy(mol)
    mol.xy = [xy[a.map] for a in mol.atoms]
    index = {a.map: i for i, a in enumerate(mol.atoms)}
    c.fixed = 1.0
    d = molecules.Drawn(mol, [np.asarray(at, float) + bond * np.asarray(p, float) for p in mol.xy])
    dotted = {index[n] for n in pairs}
    for i, a in enumerate(mol.atoms):
        n = a.map
        if n in names:                              # a guest, or an open end ("")
            if names[n]:
                near = mol._near(i)
                left = bool(near) and mol.xy[near[0]][0] > mol.xy[i][0] + 0.1          # the bond goes to the letter beside it
                parts = _parts(names[n], left)
                wide = [molecules._symbol(s, k) for s, k in parts]
                first = wide[-1 if left else 0][1]
                x = d.at[i][0] + (first / 2 - sum(w for _, w in wide) if left else -first / 2)
                d.boxes[i] = []
                for t, w in wide:
                    d.boxes[i].append(molecules._write(c, (x + w / 2, d.at[i][1]), t, w, colours.get(n, "ink")))
                    x += w
        elif a.symbol != "C" or n in letters or a.charge:
            side = h.get(n) or molecules._side(mol, i, i in dotted)
            d.boxes[i] = molecules._letters(c, d.at[i], a.symbol, a.h, side, colours.get(n, ink))
    for n, q in charge.items():
        mol.atoms[index[n]].charge = q
    molecules._bonds(c, d, bond, set(), "lines")
    molecules._electrons(c, d, dotted, {}, ink)
    drawn = []
    for s, e in arrows:
        molecules.push(c, d, mech.Arrow(tuple(s), tuple(e)), index, color="accent", others=drawn)
    return d, index


FLIP = {"NO2": ["O2", "N"], "OCH3": ["H3", "C", "O"], "CH3": ["H3", "C"], "CF3": ["F3", "C"], "NH2": ["H2", "N"], "CN": ["N", "C"]}


def _parts(guest, left):
    """The letters of a guest as (symbol, number), in the order in which they are written: O2N to the left of a ring, NO2 to the right."""
    words = FLIP.get(guest, [guest]) if left else [guest]
    out = []
    for w in words:
        k = 0
        while k < len(w):
            n = k + 1
            while n < len(w) and w[n].islower():
                n += 1
            m = n
            while m < len(w) and w[m].isdigit():
                m += 1
            out.append((w[k:n], int(w[n:m] or 1)))
            k = m
    return out


def general(c, mol, x, y, xy, names=None, colours=None, pairs=(), arrows=(), bond=0.62, letters=(), h=None, ink=None, charge=None,
            anchor=None, middle=False):
    """A drawing from SMILES with a number at each atom and their places xy. Its left side is at x and its middle at y; with middle, its
    middle is at (x, y); with anchor, the atom of that number is at (x, y). Gives the drawing and the function at(n)."""
    how = (names or {}, colours or {}, pairs, arrows, bond, letters, h or {}, ink, charge or {})
    d, index = _general(Canvas(), mol, xy, (0, 0), *how)
    if anchor is not None:
        p = (x - d.at[index[anchor]][0], y - d.at[index[anchor]][1])
    else:
        b = d.box
        p = (x - ((b[0] + b[2]) / 2 if middle else b[0]), y - (b[1] + b[3]) / 2)
    d, index = _general(c, mol, xy, p, *how)
    return d, lambda n: d.at[index[n]]


def ring(c, side, x, y, para="", meta="", ortho="", up=False, turn=0, colours=None, names=None, **kw):
    """The benzene ring with a side group (a name of SIDES) and one guest. up turns the drawing, so that the side group stands above."""
    smiles, places = SIDES[side]
    text = RING.format(side=smiles)
    xy = dict(HEX) | places
    names, colours = dict(names or {}), dict(colours or {})
    for guest, at, old in ((para, 4, "[cH:4]1"), (meta, 3, "[cH:3]1"), (ortho, 2, "[cH:2]")):
        if guest:
            n = 20 + at
            new = f"[c:{at}]1([CH3:{n}])" if at == 4 else f"[c:{at}]1[CH3:{n}]" if at == 3 else f"[c:{at}]([CH3:{n}])"
            text = text.replace(old, new)
            xy[n] = tuple(2 * np.asarray(HEX[at]))
            names[n] = guest
    a = math.radians(90 if up else turn)
    xy = {n: (p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a)) for n, p in xy.items()}
    return general(c, text, x, y, xy, names=names, colours=colours, **kw)


# ---------------------------------------------------------------------------------------------- things
def flask(c, x, y, h=1.0, liquid=IN, level=0.45, k=0.72):
    """A flask with its foot on (x, y): the cone, the neck and the liquid up to a share of the height of the cone."""
    w, neck, cone = 0.42 * h, 0.13 * h, 0.7 * h
    def half(t):
        return w + (neck - w) * t
    if level:
        c.polygon([(x - w, y), (x + w, y), (x + half(level), y + level * cone), (x - half(level), y + level * cone)],
                  fill=tint(liquid, k), color=None, layer=FILL)
    c.path([(x - neck, y + h), (x - neck, y + cone), (x - w, y), (x + w, y), (x + neck, y + cone), (x + neck, y + h)], color="ink", width=0.9)
    c.segment((x - 1.35 * neck, y + h), (x + 1.35 * neck, y + h), color="ink", width=0.9)


def clock(c, x, y, r=0.3, share=0.0, colour="accent"):
    """A stop watch; share is the part of the turn that has passed."""
    if share:
        a = np.linspace(math.pi / 2, math.pi / 2 - 2 * math.pi * share, 40)
        c.polygon([(x, y), *[(x + r * math.cos(t), y + r * math.sin(t)) for t in a]], fill=tint(colour, 0.6), color=None, layer=FILL)
    c.circle((x, y), r, color="ink", width=0.9)
    c.segment((x, y + r), (x, y + 1.28 * r), color="ink", width=1.4)
    a = math.pi / 2 - 2 * math.pi * share
    c.segment((x, y), (x + 0.78 * r * math.cos(a), y + 0.78 * r * math.sin(a)), color="ink", width=1.1)


def bar(c, x, y, length, high=0.2, colour=PULL, k=0.35):
    """A bar from x to x + length with its middle at the height y."""
    c.polygon([(x, y - high / 2), (x + length, y - high / 2), (x + length, y + high / 2), (x, y + high / 2)], fill=tint(colour, k),
              color=colour, width=0.7)


__all__ = ["BENZYL", "CENTRE", "EIGHT", "ESTERS_ORTHO", "FILL", "FULL", "GREY", "HEIGHT_NINE", "IN", "IN_ACETONE_25", "IN_ACID_100", "IN_ETHANOL_25",
           "META", "MINUS", "NINE", "OUT", "PARA", "PHENOLS", "PLUS", "POINT", "POOR", "PULL", "PUSH", "RATE_NAME", "RHO", "RHO_NINE", "RICH",
           "SIGMA", "SIGMA_NAME", "SIGMA_OTHER", "band", "bar", "card", "clock", "dot", "esters", "figure", "fit", "flask", "formula", "general",
           "graph", "letter", "lg", "line", "model", "name", "num", "page", "relative", "ring", "say", "sigma", "tint"]
