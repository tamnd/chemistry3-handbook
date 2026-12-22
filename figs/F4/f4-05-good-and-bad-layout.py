"""F4, Chapter 5, fig:ske-layout. Ibuprofen five times: one good drawing and four that are right and hard to read."""

import numpy as np
from _f4_skel import MARK, MINUS, bonds, cross, hook, page

from chb.figlib import FULL, elements, figure, molecules

COLOURS = "real"
MOL = molecules.structure("structures/ibuprofen.yaml")
assert MOL.formula == "C13H18O2"
XY = np.array(MOL.xy, float)
CHAIN, ACID, RING = [0, 1, 2, 3], [8, 9, 10, 11, 12], [4, 5, 6, 7, 13, 14]
assert [b for b in ((b.a, b.b) for b in MOL.bonds) if b in ((3, 4), (7, 8))] == [(3, 4), (7, 8)]


def turned(xy, atoms, centre, deg):
    """The atoms turned about a place."""
    out, a = xy.copy(), np.radians(deg)
    m = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    out[atoms] = (xy[atoms] - centre) @ m.T + centre
    return out


def unit(v):
    return v / np.hypot(*v)


def crossing():
    """The chain of four carbons lies across the ring."""
    return turned(XY, CHAIN, XY[4], 150)


def squeezed():
    """The two ends of the chain, and the two oxygens, stand close together."""
    out = XY.copy()
    for centre, start, ends in ((1, 3, (0, 2)), (10, 8, (11, 12))):
        ahead = unit(XY[centre] - XY[start])
        for k, n in enumerate(ends):
            a = np.radians((17, -17)[k])
            out[n] = XY[centre] + np.array([np.cos(a) * ahead[0] - np.sin(a) * ahead[1], np.sin(a) * ahead[0] + np.cos(a) * ahead[1]])
    return out


def straight():
    """Three carbons in one line with the ring, so that two corners are gone."""
    out = XY.copy()
    v = unit(XY[3] - XY[4])
    out[1], out[0] = XY[3] + v, XY[3] + 2 * v
    out[2] = out[1] + np.array([-v[1], v[0]])
    return out


def uneven():
    """A ring with sides of many lengths."""
    out = XY.copy()
    for n, dx, dy in ((5, 0.1, 0.25), (13, -0.05, 0.3), (14, 0.2, -0.15), (6, -0.15, 0.1)):
        out[n] = out[n] + np.array([dx, dy])
    return out


def draw(c, xy, p, bond=0.6):
    """The bonds of the record between these places, with the middle at p. A straight chain keeps its lines, without a letter."""
    at = (xy - (xy.min(axis=0) + xy.max(axis=0)) / 2) * bond + np.array(p)
    middle = at[RING].mean(axis=0)
    for b in MOL.bonds:
        i, j = b.a, b.b
        u = unit(at[j] - at[i])
        end = at[j] - (0.2 * u if MOL.atoms[j].symbol == "O" else 0)
        if b.order == 1:
            bonds(c, (at[i], end), [(0, 1)])
        elif i in RING:
            side = 1 if np.dot(np.array([-u[1], u[0]]), middle - at[i]) > 0 else -1
            bonds(c, (at[i], end), [(0, 1, 2, side)], off=0.075)
        else:
            bonds(c, (at[i], end), [(0, 1, 2, 0)])
    red = elements.word_colour("O")
    c.label(at[11], r"\mathrm{O}", pos="center", color=red)
    c.label((at[12][0] + 0.13, at[12][1]), r"\mathrm{OH}", pos="center", color=red)


FIVE = ((XY, "good", True), (crossing(), "lines cross", False), (squeezed(), "no room", False), (straight(), "corners gone", False),
        (uneven(), "uneven ring", False))


@figure("f4-05-good-and-bad-layout", size=(FULL, 3.05), aspect="auto", kind="drawing",
        alt="Ibuprofen five times, with the same bonds each time. The first drawing has a regular ring and angles of 120 degrees. In the "
            "second the chain lies across the ring. In the third the branches stand close together. In the fourth a part of the chain is "
            "straight, so that corners are gone. In the fifth the ring has uneven sides.")
def good_and_bad_layout(c):
    page(c, FULL, 3.05)
    for (xy, words, good), (x, y) in zip(FIVE, ((2.4, 6.15), (6.7, 6.15), (10.9, 6.15), (4.2, 2.15), (9.6, 2.15)), strict=True):
        draw(c, xy, (x, y))
        c.text((x + 0.15, y - 1.72), r"\strut " + words, color=MARK if good else MINUS)
        (hook if good else cross)(c, x + 0.15 - len(words) * 0.095 - 0.22, y - 1.72, r=0.12)
