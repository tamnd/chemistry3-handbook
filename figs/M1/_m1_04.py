"""Shared by the figures of M1, Chapter 4: crowds of units that join by chance, chains of squares and of rods with two sorts of ends, zigzag
chains with their letters, graphs, and the measured molar masses of a polyester that grows in the hot solid."""

import csv
import math
import random

import numpy as np
from _m1 import GREY, LOOSE, ONE, RIGHT, STRUT, THREE, TWO, WRONG, brackets, cross, hook, page, tint
from _m1_numbers import length, mass

from chb import molecule as mole
from chb.figlib import BACK, MARK, molecules
from chb.figlib import physics as ph
from chb.figlib.tikz import FILL, Canvas

R3 = math.sqrt(3) / 2
WATER, WARM = "#1D4ED8", "#FDE9D3"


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


# ------------------------------------------------------------------------------------------ crowds
def crowd(units, links, seed):
    """The lengths of the chains, the longest first, after so many links between units with two ends. Each link takes a free end of one chain
    and a fitting free end of another one by chance. Rings do not form."""
    dice, chains = random.Random(seed), [1] * units
    for _ in range(links):
        i, j = sorted(dice.sample(range(len(chains)), 2))
        chains[i] += chains.pop(j)
    return sorted(chains, reverse=True)


def rows(lengths, wide, gap=0.8):
    """The chains in rows of at most `wide` steps. A chain is never cut."""
    out = []
    for n in lengths:
        for r in out:
            if sum(r) + gap * len(r) + n <= wide:
                r.append(n)
                break
        else:
            if n > wide:
                raise ValueError(f"a chain of {n} units is longer than the row")
            out.append([n])
    return out


def squares(c, x, y, n, step=0.2, colour=ONE, single=TWO):
    """A chain of n units as squares in a row, with its left side at x and its middle at y. Gives its right side."""
    q = 0.72 * step
    ink = colour if n > 1 else single
    if n > 1:
        c.segment((x + step / 2, y), (x + (n - 0.5) * step, y), color=ink, width=1.0)
    for k in range(n):
        a = x + k * step + (step - q) / 2
        c.polygon([(a, y - q / 2), (a + q, y - q / 2), (a + q, y + q / 2), (a, y + q / 2)], fill=ink if n > 1 else tint(ink, 0.7), color=ink, width=0.6)
    return x + n * step


def pack(c, x, y, lengths, wide, step=0.2, high=0.3, gap=0.8, **kw):
    """The chains as rows of squares, with the upper left corner at (x, y). Gives the height of the lowest row."""
    for r, row in enumerate(rows(lengths, wide, gap)):
        a = x
        for n in row:
            a = squares(c, a, y - (r + 0.5) * high, n, step, **kw) + gap * step
    return y - (r + 1) * high


def coil(n, box, dice, step=0.055, turn=0.55):
    """The line of a chain with n units that bends by chance and stays in the box."""
    x0, y0, x1, y1 = box
    x, y, a = dice.uniform(x0, x1), dice.uniform(y0, y1), dice.uniform(0, 2 * math.pi)
    out = [(x, y)]
    for _ in range(n):
        for _ in range(60):
            b = a + dice.uniform(-turn, turn)
            p, q = x + step * math.cos(b), y + step * math.sin(b)
            if x0 < p < x1 and y0 < q < y1:
                break
            a += 0.35
        x, y, a = p, q, b
        out.append((x, y))
    return out


# ------------------------------------------------------------------------------------------ rods with two ends
def end(c, x, y, kind, r=0.11):
    """A free end: acid is full, amine or alcohol is open, and a guest is a crossed square."""
    if kind == "acid":
        c.circle((x, y), r, fill=ONE, color=ONE, width=0.9, layer=MARK)
    elif kind == "amine":
        c.circle((x, y), r, fill="white", color=TWO, width=1.3, layer=MARK)
    else:
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill="white", color="ink", width=1.0, layer=MARK)
        c.segment((x - r, y - r), (x + r, y + r), color="ink", width=1.0, layer=MARK)
        c.segment((x - r, y + r), (x + r, y - r), color="ink", width=1.0, layer=MARK)


def rod(c, x, y, long, first, last, colours, r=0.11):
    """A chain of units as thick strokes in the colours of the list, with its two ends. Gives its right side."""
    n = len(colours)
    s = long / n
    for k, ink in enumerate(colours):
        c.segment((x + k * s + 0.03, y), (x + (k + 1) * s - 0.03, y), color=ink, width=3.2)
    end(c, x, y, first, r)
    end(c, x + long, y, last, r)
    return x + long


# ------------------------------------------------------------------------------------------ molecules
def shape(c, name, x, y, **kw):
    """The skeletal formula of a record with its middle at (x, y)."""
    mol = molecules.structure(f"structures/{name}.yaml")
    b = molecules.skeletal(Canvas(), mol, **kw).box
    return molecules.skeletal(c, mol, at=(x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), **kw)


def zig(tokens, up=True):
    """The SMILES with atom maps and the places of an open zigzag chain. The tokens are C, O, N (with its H), CO (with =O), CM (with a CH3 branch)
    and P (a benzene ring that is joined at 1 and 4). Gives (smiles, xy, first and last number, list of the numbers of each token)."""
    smiles, xy, groups, n = "", {}, [], 0
    x, y = 0.0, 0.0
    low = not up
    for k, t in enumerate(tokens):
        n += 1
        out = 1 if low is False else -1
        if t == "P":
            r = [n + j for j in range(6)]
            a = -30 if low else 30           # the axis of the ring goes on in the direction of the last bond
            u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
            v = np.array([-u[1], u[0]])
            p = np.array([x, y])
            place = [p, p + 0.5 * u + R3 * v, p + 1.5 * u + R3 * v, p + 2 * u, p + 1.5 * u - R3 * v, p + 0.5 * u - R3 * v]
            for m, q in zip(r, place, strict=True):
                xy[m] = tuple(q)
            smiles += f"[C:{r[0]}]1=[CH:{r[1]}][CH:{r[2]}]=[C:{r[3]}]([CH:{r[4]}]=[CH:{r[5]}]1)"
            groups.append(r)
            n += 5
            x, y = place[3] + u
            continue
        xy[n] = (x, y)
        own = [n]
        end = k in (0, len(tokens) - 1)
        if t == "C":
            smiles += f"[CH3:{n}]" if end else f"[CH2:{n}]"
        elif t == "O":
            smiles += f"[O:{n}]"
        elif t == "N":
            smiles += f"[NH:{n}]"
        elif t in ("CO", "CM"):
            xy[n + 1] = (x, y + out)
            smiles += f"[C:{n}](=[O:{n + 1}])" if t == "CO" else f"[CH:{n}]([CH3:{n + 1}])"
            own.append(n + 1)
            n += 1
        else:
            raise ValueError(t)
        groups.append(own)
        x, y = x + R3, y + (0.5 if low else -0.5)
        low = not low
    return smiles, xy, groups


def piece(c, tokens, x, y, bond=0.6, up=True, ends=("", ""), **kw):
    """A chain of tokens (see `zig`) with its first atom at (x, y). ends are "OH" or "NH2", or "" for a bond that ends free. Gives the drawing and
    the function at(token, k) for the place of the atom k of a token; the ends are the tokens -1 and len(tokens)."""
    smiles, xy, groups = zig(["C", *tokens, "C"], up)
    for k, t in zip((groups[0][0], groups[-1][0]), ends, strict=True):
        if t:
            smiles = smiles.replace(f"[CH3:{k}]", f"[{t}:{k}]")
    mol = mole.read(smiles)
    index = {a.map: i for i, a in enumerate(mol.atoms)}
    mol.xy = [xy[a.map] for a in mol.atoms]
    first = np.asarray(mol.xy[0], float) - np.asarray(xy[groups[0][0]], float)
    d = molecules.skeletal(c, mol, at=tuple(np.array([x, y], float) + bond * first), bond=bond, **kw)
    return d, lambda t, k=0: d.at[index[groups[t + 1][k]]]


def dots(c, p, side, n=3, gap=0.13):
    """The dots that say "the chain goes on", from p to the left (-1) or to the right (1)."""
    for k in range(n):
        c.circle((p[0] + side * gap * (k + 1.2), p[1]), 0.032, n=12, fill="ink", color=None, layer=MARK)


# ------------------------------------------------------------------------------------------ graphs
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


def dot(c, p, kind="circle", colour=ONE, r=0.085):
    """A measured point: a circle, an open circle, a square or a triangle."""
    x, y = p
    kw = {"color": colour, "width": 1.0, "layer": MARK}
    if kind in ("circle", "open"):
        c.circle((x, y), r, fill=colour if kind == "circle" else "white", **kw)
    elif kind == "square":
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour, **kw)
    else:
        c.polygon([(x - 1.2 * r, y - r), (x + 1.2 * r, y - r), (x, y + 1.2 * r)], fill=colour, **kw)


# ------------------------------------------------------------------------------------------ the measured polyester
PEF = 91.07                                             # g/mol for one unit, as the text prints it; the repeat unit of 182.13 g/mol holds two


def masses(catalyst="TIS"):
    """{temperature: [(hours, number average in g/mol)]} from data/M1/polyester-in-the-solid."""
    with open("data/M1/polyester-in-the-solid/extract/molar-mass.csv", newline="", encoding="utf-8") as f:
        table = [r for r in csv.DictReader(f) if r["catalyst"] == catalyst]
    start = [(0.0, int(r["Mn_g_per_mol"])) for r in table if not r["t_C"]]
    return {t: start + [(float(r["time_h"]), int(r["Mn_g_per_mol"])) for r in table if r["t_C"] == str(t)] for t in (190, 200, 205)}


SOLID = masses()
assert round(mass({"C": 8, "H": 6, "O": 5}), 2) == 182.13 and [len(v) for v in SOLID.values()] == [5, 5, 5]
assert [round(m / PEF, 1) for _, m in SOLID[205]] == [56.6, 91.5, 112.9, 124.2, 143.9]

__all__ = ["BACK", "FILL", "GREY", "LOOSE", "MARK", "ONE", "PEF", "R3", "RIGHT", "SOLID", "STRUT", "THREE", "TWO", "WARM", "WATER", "WRONG", "brackets", "coil", "cross",
           "crowd", "dot", "dots", "end", "graph", "hook", "length", "lines", "mass", "pack", "page", "panel", "piece", "rod", "rows", "shape", "squares", "tint",
           "words"]
