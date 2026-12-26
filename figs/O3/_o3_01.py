"""Shared by the figures of O3, Chapter 1: molecules with a heavy oxygen atom, two axes, halves of a molecule, bars and small icons.

    d, at = general(c, ESTER, FLAT, 1.0, 2.0)           # a drawing from a SMILES string with atom maps
    heavy(c, at(6))                                     # the 18 of a heavy oxygen atom
    at = axes(c, (1, 6, 1, 4), (0, 2), (0, 8), [0, 1, 2], [0, 4, 8], "concentration of B", "rate")
"""

import math

import numpy as np
from _o3 import CENTRE, GREY, HEAVY, IN, LEFT_OVER, LINES, MODELS, OUT, POINT, RULED_OUT, STRUT, computed, cross, hook, kill, leave, measured, page, state, tag, two
from _o3_ideas import blank, box, card, link, point, years

from chb import molecule as mole
from chb.figlib import molecules, tint
from chb.figlib.tikz import FILL, MARK, Canvas

R3 = math.sqrt(3) / 2
ESTER = "[CH3:3][C:4](=[O:5])[O:6][CH2:7][CH3:8]"
ACID_ION = "[CH3:3][C:4](=[O:5])[O-:6]"
ALCOHOL = "[OH:6][CH2:7][CH3:8]"
FLAT = {3: (-R3, -0.5), 4: (0, 0), 5: (0, 1), 6: (R3, -0.5), 7: (2 * R3, 0), 8: (3 * R3, -0.5)}
DARK, LIGHT = "#1E3A5F", "#F2C879"                       # the two kinds of halves in a crossover test: they differ in grey too


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def lines(c, x, y, rows, colour="ink", pos="center", leading=0.42, **kw):
    """Words on more than one line, with their middle at the height y."""
    for k, t in enumerate(rows):
        words(c, x, y + leading * ((len(rows) - 1) / 2 - k), t, colour, pos, **kw)


def frame(c, x0, y0, x1, y1, colour=GREY, k=0.94, width=0.8, r=0.12, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, r, fill=tint(colour, k), color=colour, width=width, layer=FILL, dash=dash)


def way(c, x, y, length=0.9, colour="ink", above="", below=""):
    """The arrow of a reaction with its left end at x, and words over and under it."""
    c.arrow((x, y), (x + length, y), color=colour, width=0.9)
    if above:
        words(c, x + length / 2, y + 0.3, above, colour)
    if below:
        words(c, x + length / 2, y - 0.3, below, colour)


def heavy(c, p, side=(0.3, 0.2)):
    """The mark of heavy oxygen: a small 18 beside the letter of its atom, on a light spot."""
    c.circle(p, 0.27, n=48, fill=tint(HEAVY, 0.72), color=None, layer=FILL)
    c.text((p[0] + side[0], p[1] + side[1]), r"\textbf{18}", color=HEAVY, size="scriptsize", gap=0)


def _general(c, smiles, xy, at, colours, bond, dashed):
    mol = mole.read(smiles)
    index = {a.map: i for i, a in enumerate(mol.atoms)}
    mol.xy = [xy[a.map] for a in mol.atoms]
    c.fixed = 1.0
    d = molecules.Drawn(mol, [np.asarray(at, float) + bond * np.asarray(p, float) for p in mol.xy])
    for i, a in enumerate(mol.atoms):
        if a.symbol != "C" or a.charge:
            d.boxes[i] = molecules._letters(c, d.at[i], a.symbol, a.h, molecules._side(mol, i, False), colours.get(a.map, "ink"))
    molecules._bonds(c, d, bond, set(), "lines")
    if dashed:
        p, q = (d.at[index[n]] for n in dashed)
        c.segment(p + 0.12 * (q - p), p + 0.7 * (q - p), color="white", width=4)
        c.segment(p + 0.02 * (q - p), p + 0.68 * (q - p), color=RULED_OUT, width=1.3, dash="dashed")
    molecules._electrons(c, d, set(), {}, "ink")
    return d, index


def general(c, smiles, xy, x, y, colours=None, bond=0.75, dashed=None):
    """A drawing from a SMILES string with atom maps, with its left side at x and its middle at y. xy has the place of each number in bonds.
    dashed is a pair of numbers (a carbon atom first) whose bond breaks. Gives the drawing and the function at(n)."""
    say = (colours or {}, bond, dashed)
    b = _general(Canvas(), smiles, xy, (0, 0), *say)[0].box
    d, index = _general(c, smiles, xy, (x - b[0], y - (b[1] + b[3]) / 2), *say)
    return d, lambda n: d.at[index[n]]


def record(c, name, k, x, y, wide=None, **kw):
    """The state k of a mechanism in mechanisms/ with its left side at x (or in the middle of the room wide) and its middle at y."""
    m = molecules.mechanism(f"mechanisms/{name}.yaml")
    if wide:
        cc = Canvas()
        b = molecules.state(cc, m, k, (0, 0), **kw).box
        x += (wide - (b[2] - b[0])) / 2
    return state(c, m, k, x, y, **kw)


def axes(c, box, xs, ys, xticks, yticks, xname, yname, xwords=None, ywords=None):
    """Two plain axes. Gives a function that turns a pair of values into a place in centimetres."""
    x0, x1, y0, y1 = box
    at = lambda u, v: (x0 + (u - xs[0]) / (xs[1] - xs[0]) * (x1 - x0), y0 + (v - ys[0]) / (ys[1] - ys[0]) * (y1 - y0))
    c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.7)
    for i, t in enumerate(xticks):
        c.tick(at(t, ys[0]), (0, 1), length=5)
        c.text((at(t, 0)[0], y0 - 0.3), STRUT + (xwords[i] if xwords else f"{t:g}"), color="mutedtext")
    for i, t in enumerate(yticks):
        c.tick(at(xs[0], t), (1, 0), length=5)
        c.text((x0 - 0.15, at(0, t)[1]), STRUT + (ywords[i] if ywords else f"{t:g}"), pos="left", gap=0, color="mutedtext")
    c.text(((x0 + x1) / 2, y0 - (0.75 if xticks else 0.3)), STRUT + xname)
    c.text((x0 - 0.1, y1 + 0.28), STRUT + yname, pos="right", gap=0)
    return at


def half(c, x, y, side, kind, r=0.24, width=0.7):
    """One half of a molecule: the left half disc (side -1) or the right one (1), dark ("d") or light ("l")."""
    a = np.linspace(math.pi / 2, 3 * math.pi / 2, 24) if side < 0 else np.linspace(-math.pi / 2, math.pi / 2, 24)
    c.polygon([(x + r * math.cos(t), y + r * math.sin(t)) for t in a], fill=DARK if kind == "d" else LIGHT, color="ink", width=width)


def pair(c, x, y, kinds, r=0.24, gap=0.05):
    """A molecule of two halves, kinds such as "dl"."""
    half(c, x - gap / 2, y, -1, kinds[0], r)
    half(c, x + gap / 2, y, 1, kinds[1], r)


def bars(c, x, y0, high, values, names, wide=0.62, step=0.95, colours=(DARK, "#8C9A8A", LIGHT), error=None, top=100, digits=""):
    """Three bars for the shares of the products in percent, with their numbers over them."""
    c.segment((x - 0.15, y0), (x + 2 * step + wide + 0.15, y0), color="ink", width=0.8)
    for k, (v, n, ink) in enumerate(zip(values, names, colours, strict=True)):
        left, up = x + k * step, high * v / top
        if v:
            c.polygon([(left, y0), (left + wide, y0), (left + wide, y0 + up), (left, y0 + up)], fill=ink, color="ink", width=0.7)
        if error:
            e, m = high * error / top, left + wide / 2
            c.segment((m, y0 + up - e), (m, y0 + up + e), color="#111827", width=1.2)
            for s in (-1, 1):
                c.segment((m - 0.09, y0 + up + s * e), (m + 0.09, y0 + up + s * e), color="#111827", width=1.0)
            up += e
        words(c, left + wide / 2, y0 + up + 0.22, f"{v:g}{digits}")
        if n:
            words(c, left + wide / 2, y0 - 0.26, n, "mutedtext")


def flask(c, x, y, h=1.5, fill="#F9A8D4", level=0.55):
    """A conical flask with the middle of its base at (x, y)."""
    w = 0.42 * h
    c.polygon([(x - w, y), (x + w, y), (x + w - level * 0.8 * w, y + 0.7 * level * h), (x - w + level * 0.8 * w, y + 0.7 * level * h)], fill=fill, color=None, layer=FILL)
    c.path([(x - 0.13 * h, y + h), (x - 0.13 * h, y + 0.62 * h), (x - w, y), (x + w, y), (x + 0.13 * h, y + 0.62 * h), (x + 0.13 * h, y + h)], color="ink", width=1.1)
    c.segment((x - 0.18 * h, y + h), (x + 0.18 * h, y + h), color="ink", width=1.1)


__all__ = ["ACID_ION", "ALCOHOL", "CENTRE", "Canvas", "DARK", "ESTER", "FILL", "FLAT", "GREY", "HEAVY", "IN", "LEFT_OVER", "LIGHT", "LINES", "MARK", "MODELS", "OUT", "POINT",
           "R3", "RULED_OUT", "STRUT", "axes", "bars", "blank", "box", "card", "computed", "cross", "flask", "frame", "general", "half", "heavy", "hook", "kill",
           "leave", "lines", "link", "math", "measured", "molecules", "np", "page", "pair", "point", "record", "state", "tag", "tint", "two", "way", "words", "years"]
