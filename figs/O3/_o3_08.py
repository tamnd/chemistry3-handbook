"""Shared by the figures of O3, Chapter 8: the light and the heavy atom, hills with two floors, graphs in centimetres, a line on which
the same distance is the same factor, and molecules from SMILES.

    f = graph(c, (1.2, 1.0, 8.0, 6.0), (0, 100), (0, 9), "temperature", "effect", xticks, yticks)
    curve(c, f, lambda t: largest(2900, 2100, t), 0, 100)
    road(c, [(1, 1), (4, 5), (7, 0.5)])                 # a smooth way through valleys and passes
    floor(c, 1, 1.6, 0.8, HEAVY, "D")                   # one step of a ladder, with its letter
    ball(c, 2, 2, "D")                                  # an atom; D is always larger here and has its letter
    d, at = general(c, "[CH3:1][CH:2]=[O:3]", 1, 2, {1: (0, 0), 2: (1, 0), 3: (1.5, 0.9)})

The light atom is teal and the heavy one is purple, and both always have their letter, so that each figure reads in grey too.
"""

import copy
import math

import numpy as np
from _o3 import CENTRE, GREY, HEAVY, IN, OUT, POINT, POOR, RICH, STRUT, bent, both, cross, hook, model, page, tint

from chb import mechanism as mech
from chb import molecule as mole
from chb.figlib import figure, molecules
from chb.figlib import physics as pl
from chb.figlib.tikz import FILL, Canvas

FULL = 5.3
LIGHT = CENTRE
KAPPA = 0.01196266                                        # kJ/mol for one wavenumber (cm-1)
R = 0.008314462


def largest(high, low, celsius):
    """The largest usual effect, from the two wavenumbers (law:kie-zero-point)."""
    return math.exp(KAPPA * (high - low) / 2 / (R * (celsius + 273.15)))


# ---------------------------------------------------------------------------------------------- words
def say(c, x, y, words, colour="ink", pos="center", **kw):
    c.text((x, y), words if words.startswith("$") else STRUT + words, color=colour, pos=pos, gap=kw.pop("gap", 0), **kw)


def lines(c, x, y, rows, colour="ink", pos="center", step=0.42):
    """Some rows of words, the first one at the height y."""
    for k, t in enumerate([rows] if isinstance(rows, str) else rows):
        say(c, x, y - k * step, t, colour, pos)


def frame(c, x0, y0, x1, y1, colour=GREY, fill="white", width=0.8, r=0.12, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=colour, width=width, layer=FILL, dash=dash)


def letter(c, x, y, t, colour="ink"):
    c.circle((x, y), 0.24, color=colour, width=0.9, fill="white")
    c.text((x, y), r"\textbf{" + t + "}", color=colour)


# ---------------------------------------------------------------------------------------------- graphs
def num(v, digits=1):
    return "$0$" if abs(v) < 1e-9 else f"${v:.{digits}f}$"


def graph(c, box, xr, yr, x, y, xticks, yticks, xd=0, yd=0, grid=True, xl=None, yl=None, low=0.78, xpos=None):
    """A frame of a graph. x and y are the names of the axes: the first one stands under the axis, the second one over its top."""
    f = pl.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xticks, yticks=yticks, xticklabels=xl or [num(v, xd) for v in xticks],
           yticklabels=yl or [num(v, yd) for v in yticks], grid=grid, over=0.2)
    if x:
        say(c, (box[0] + box[2]) / 2 if xpos is None else xpos, box[1] - low, x)
    if y:
        say(c, box[0] - 0.1, box[3] + 0.45, y, pos="right")
    return f


def curve(c, f, rule, x0, x1, colour="accent", width=1.4, dash="solid", n=60):
    c.path([tuple(f(x, rule(x))) for x in np.linspace(x0, x1, n)], color=colour, width=width, dash=dash)


def dot(c, f, x, y, words="", pos="right", colour=POINT, hollow=False, r=0.085, gap=4):
    p = tuple(f(x, y))
    c.circle(p, r, fill="white" if hollow else colour, color=colour, width=1.0)
    if words:
        c.text(p, words, pos=pos, color="ink", gap=gap)
    return p


def factor_line(c, x0, x1, y, low, high, ticks, digits=1):
    """A line on which the same distance is the same factor. Gives a function from a number to its x."""
    def at(v):
        return x0 + (x1 - x0) * math.log(v / low) / math.log(high / low)
    c.segment((x0, y), (x1, y), color="ink", width=1.1)
    for v in ticks:
        c.segment((at(v), y - 0.1), (at(v), y + 0.1), color="ink", width=0.9)
        c.text((at(v), y - 0.14), f"${v:.{digits}f}$" if v < 2 else f"${v:g}$", pos="below", gap=2)
    return at


# ---------------------------------------------------------------------------------------------- hills, floors, atoms and springs
def height(points, x):
    """The height of the way at x: smooth, and flat at each point of the list."""
    for (a, p), (b, q) in zip(points, points[1:], strict=False):
        if a <= x <= b:
            return p + (q - p) * (1 - math.cos(math.pi * (x - a) / (b - a))) / 2
    return points[0][1] if x < points[0][0] else points[-1][1]


def road(c, points, colour="ink", width=1.3, dash="solid", x0=None, x1=None, ends=0.0):
    """A smooth way through valleys and passes. ends lets it rise a little at both ends."""
    a, b = points[0][0] if x0 is None else x0, points[-1][0] if x1 is None else x1
    pts = [(x, height(points, x)) for x in np.linspace(a, b, 120)]
    if ends:
        up = [(points[0][0] - 0.5 * t, points[0][1] + ends * t * t) for t in np.linspace(1, 0.05, 10)]
        down = [(points[-1][0] + 0.5 * t, points[-1][1] + ends * t * t) for t in np.linspace(0.05, 1, 10)]
        pts = up + pts + down
    c.path(pts, color=colour, width=width, dash=dash)


def floor(c, x, y, half, colour, words="", side=1, width=1.8, dash="solid", gap=3):
    """One floor of a ladder, with its middle at (x, y) and its letter beside it."""
    c.segment((x - half, y), (x + half, y), color=colour, width=width, dash=dash)
    if words:
        c.text((x + side * half, y), words, pos="right" if side > 0 else "left", color=colour, gap=gap)


def span(c, x, y0, y1, words="", colour="ink", pos="right", gap=3):
    """The distance between two heights, as an arrow with two heads."""
    c.arrow((x, y0), (x, y1), color=colour, width=0.8, both=True)
    if words:
        c.text((x, (y0 + y1) / 2), words, pos=pos, color=colour, gap=gap)


def ball(c, x, y, words="H", r=None, colour=None):
    colour = colour or (HEAVY if words in ("D", "13") else LIGHT)
    r = r or (0.34 if words == "D" else 0.24)
    c.circle((x, y), r, fill=tint(colour, 0.72), color=colour, width=1.1)
    if words:
        c.text((x, y), words, color="ink")


def spring(c, x0, x1, y, turns=9, high=0.13, colour="ink", width=1.0):
    n = 2 * turns
    a = 0.12 * (x1 - x0)
    pts = [(x0, y), (x0 + a, y)]
    pts += [(x0 + a + (x1 - x0 - 2 * a) * (k + 0.5) / n, y + (high if k % 2 else -high)) for k in range(n)]
    c.path([*pts, (x1 - a, y), (x1, y)], color=colour, width=width)


# ---------------------------------------------------------------------------------------------- a carbon atom in space, by hand
def cut(p, q, a, b):
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    return (p[0] + a * u[0], p[1] + a * u[1]), (q[0] - b * u[0], q[1] - b * u[1]), u


def bond(c, p, q, kind="plain", a=0.2, b=0.2, colour="ink"):
    """A bond from p to q that leaves room for the letters: plain, half (made or broken in part), front or back."""
    p, q, u = cut(p, q, a, b)
    n = (-u[1], u[0])
    if kind == "front":
        c.polygon([p, (q[0] + 0.09 * n[0], q[1] + 0.09 * n[1]), (q[0] - 0.09 * n[0], q[1] - 0.09 * n[1])], fill=colour, color=None)
    elif kind == "back":
        for t in np.linspace(0.08, 1, 6):
            m = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
            c.segment((m[0] - 0.09 * t * n[0], m[1] - 0.09 * t * n[1]), (m[0] + 0.09 * t * n[0], m[1] + 0.09 * t * n[1]), color=colour, width=0.9)
    else:
        c.segment(p, q, color=colour, width=1.1, dash="dashed" if kind == "half" else "solid")


def atom(c, p, words, colour="ink"):
    c.text(p, words, color=colour)
    return p


# ---------------------------------------------------------------------------------------------- molecules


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


# ---------------------------------------------------------------------------------------------- the numbers of the chapter
SUGAR = [("C1", 1.119), ("C2", 1.017), ("C3", 1.009), ("C4", 0.994), ("C5", 1.004), ("C6", 1.004)]
CELSIUS = (0, 25, 50, 75, 100)
STEEP = (15.5, 11.6, 9.1, 7.4, 6.2)                      # the model of exr:kie-five-temperatures


def left_over(effect, part):
    """R/R0 in the rest when the share `part` has reacted (law:kie-what-is-left)."""
    return (1 - part) ** (1 / effect - 1)


def by_parts(n, protons, whole=2.97):
    """The rate with the share n of heavy water, when equal protons share the whole effect (eq:kie-parts)."""
    return (1 - n + n / whole ** (1 / protons)) ** protons


def chain(c, effects=None):
    """The chain of exr:kie-map, with an empty field at each carbon atom or with the effects."""
    pts = [(1.6 + 2.55 * k, 2.55 + (0.6 if k % 2 else 0)) for k in range(5)]
    for p, q in zip(pts, pts[1:], strict=False):
        bond(c, p, q, a=0.32, b=0.32)
    for k, p in enumerate(pts):
        busy = effects and float(effects[k]) > 1.01
        if busy:
            c.circle(p, 0.31, fill=tint(HEAVY, 0.72), color=HEAVY, width=1.0, layer=FILL)
        atom(c, p, "C")
        say(c, p[0] + 0.42, p[1] + (0.32 if k % 2 else -0.32), str(k + 1), "mutedtext")
        c.segment((p[0], p[1] - 0.5), (p[0], 1.4), color="muted", width=0.6, dash="dotted")
        frame(c, p[0] - 0.85, 0.65, p[0] + 0.85, 1.4, HEAVY if busy else GREY)
        if effects:
            say(c, p[0], 1.02, r"\textbf{" + effects[k] + "}" if busy else effects[k])
    for k, t, ink in ((1, "X", OUT), (2, "H", LIGHT)):
        q = (pts[k][0], pts[k][1] + 1.3)
        atom(c, q, t, ink)
        bond(c, pts[k], q, a=0.32, b=0.26)
    say(c, 0.1, 5.2, "the effect at each carbon atom" if effects else "your forecast for each carbon atom", "mutedtext", "right")
    model(c, 13.3, 5.2)


assert round(largest(2900, 2100, 25), 1) == 6.9
assert round(left_over(1.022, 0.98), 2) == 1.09


__all__ = ["CELSIUS", "CENTRE", "FILL", "FULL", "GREY", "HEAVY", "IN", "KAPPA", "LIGHT", "OUT", "POINT", "POOR", "R", "RICH", "STEEP", "SUGAR", "atom", "ball", "bent",
           "bond", "both", "by_parts", "chain", "cross", "curve", "cut", "dot", "factor_line", "figure", "floor", "frame", "general", "graph", "height", "hook", "largest", "left_over",
           "letter", "lines", "model", "num", "page", "road", "say", "span", "spring", "tint"]
