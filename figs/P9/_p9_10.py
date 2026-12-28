"""Shared by the figures of P9, Chapter 10: letters, bonds and hooks for small molecules, a chain, cuts, the numbers of the chapter.

It stands on the helpers of Chapter 5: a straight arrow is light, a wavy arrow is no light, green is a reaction, red is a cut. A hook with half
a head moves one electron, and a red dot is a single electron.
"""

from _p9_05 import (
    BACK,
    FILL,
    FULL,
    GLASS,
    GREY,
    INK,
    KJ_NM,
    LIGHT,
    MARK,
    REACT,
    REF,
    UNKNOWN,
    WRONG,
    Plot,
    W,
    bold,
    card,
    cross,
    figure,
    heat,
    lines,
    math,
    np,
    page,
    ray,
    rows,
    step,
    tint,
    words,
)
from chb.figlib import molecules

HEAT, OXY = "#B45309", "#B91C1C"
PRICE = 352                                                # the C-C bond of acetone in kJ/mol, computed in the chapter
assert (147 + -12 + 217) == PRICE


def photon(nm):
    """A mole of photons of this wavelength, in kJ."""
    return KJ_NM / nm


def atom(c, x, y, t, color=None):
    """The letters of an atom or of a group, with the middle at (x, y)."""
    c.label((x, y), rf"\mathrm{{{t}}}", pos="center", color=color or (OXY if t[0] == "O" else INK), gap=0)


def bond(c, p, q, order=1, gap=(0.0, 0.0), color=INK, width=1.1):
    """A bond from p to q with free space at its two ends."""
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    for d in {1: (0.0,), 2: (-0.05, 0.05), 3: (-0.08, 0.0, 0.08)}[order]:
        c.segment(tuple(p + gap[0] * u + d * n), tuple(q - gap[1] * u + d * n), color=color, width=width)


def dot(c, x, y, color=WRONG, r=0.065):
    """A single electron."""
    c.circle((x, y), r, fill=color, color=None, layer=MARK)


def hook(c, p, q, bulge=0.3, color="accent"):
    """A curved arrow with half a head. It moves one electron. bulge: how far it leaves the straight way, to the left if positive."""
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    n = np.array([-d[1], d[0]]) / np.linalg.norm(d)
    m = (p + q) / 2 + 2 * bulge * n
    t = np.linspace(0, 1, 40)[:, None]
    molecules._tipped(c, (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t ** 2 * q, color, half=True)


def round_way(c, x, y, r, a0, a1, color=INK, width=1.6):
    """A part of a circle with an arrow at its end, from the angle a0 to a1 in degrees."""
    t = np.radians(np.linspace(a0, a1, 40))
    c.path([(x + r * math.cos(a), y + r * math.sin(a)) for a in t], color=color, width=width, arrow="->")


def sketch(c, x, y, atoms, bonds, s=0.8, color=INK):
    """A small molecule. atoms: name -> (x, y, letters), where no letters is a corner. bonds: (name, name, order). Gives the places."""
    at = {k: (x + s * a, y + s * b) for k, (a, b, *_) in atoms.items()}
    room = {k: (0.2 if len(t[2]) < 2 else 0.27) if len(t) > 2 and t[2] else 0.0 for k, t in atoms.items()}
    for i, j, order in bonds:
        bond(c, at[i], at[j], order, (room[i], room[j]), color)
    for k, t in atoms.items():
        if room[k]:
            atom(c, *at[k], t[2])
    return at


def chain(c, points, color=GREY, width=1.6):
    """A long chain as a line."""
    c.path(points, color=color, width=width)


def chair(c, x, y, s=1.0, broken=False, color="#FFFFFF"):
    """A garden chair from the side, with its feet on the height y."""
    def at(a, b):
        return (x + s * a, y + s * b)
    c.path([at(0.05, 0), at(0.22, 1.0)], color=INK, width=2.2)
    c.path([at(1.25, 0), at(1.08, 1.0)], color=INK, width=2.2)
    c.polygon([at(0.0, 1.98), at(0.2, 1.0), at(0.33, 1.0), at(0.14, 2.02)], fill=color, color=INK, width=1.2)
    if broken:
        c.polygon([at(0.18, 1.08), at(0.62, 0.92), at(0.55, 0.78), at(0.2, 0.95)], fill=color, color=INK, width=1.2)
        c.polygon([at(1.15, 1.08), at(0.74, 0.9), at(0.68, 0.74), at(1.12, 0.95)], fill=color, color=INK, width=1.2)
    else:
        c.polygon([at(0.18, 0.95), at(1.2, 0.95), at(1.2, 1.08), at(0.18, 1.08)], fill=color, color=INK, width=1.2)


def sun(c, x, y, r=0.4):
    c.circle((x, y), r, fill="#FCD34D", color="#A16207", width=1.0)
    for k in range(12):
        a = math.tau * k / 12
        c.segment((x + 1.25 * r * math.cos(a), y + 1.25 * r * math.sin(a)), (x + 1.6 * r * math.cos(a), y + 1.6 * r * math.sin(a)), color="#A16207", width=1.1)


__all__ = [
    "BACK",
    "FILL",
    "FULL",
    "GLASS",
    "GREY",
    "HEAT",
    "INK",
    "KJ_NM",
    "LIGHT",
    "MARK",
    "OXY",
    "PRICE",
    "REACT",
    "REF",
    "UNKNOWN",
    "WRONG",
    "Plot",
    "W",
    "atom",
    "bold",
    "bond",
    "card",
    "chain",
    "chair",
    "cross",
    "dot",
    "figure",
    "heat",
    "hook",
    "lines",
    "math",
    "molecules",
    "np",
    "page",
    "photon",
    "ray",
    "round_way",
    "rows",
    "sketch",
    "step",
    "sun",
    "tint",
    "words",
]
