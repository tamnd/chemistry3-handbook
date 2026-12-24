"""Shared by the figures of F7, Chapter 5: moves as squares of numbers. Nobody types a matrix: each one comes from _f7_groups.py or from the
changes of places of Chapter 4, and the drawing only prints what it gets.

    matrix(c, (3, 2), TWO["C3"], heads=("x", "y"))         # numbers between two brackets
    tiles(c, (3, 2), TWO["C3"], 0.4)                       # the same as coloured boxes: dark blue 1, light blue a part, white 0, orange below 0
"""

import math

import numpy as np
from _f7 import IMPROPER, INVERSION, MIRROR, RIGHT, SAME, TURN, WRONG, _spot, around, mark, page, tint
from _f7_01 import DARK, PAPER, SHADE, cross, flat, hook, polar
from _f7_04 import MOVE, PLACE, SIX, TEX, colour, moved, square, then
from _f7_groups import INV, improper, mirror, turn

from chb.figlib import elements

X, Y, Z = "#9F1239", "#3F6212", "#475569"                                       # the arrows x, y, z, always with their letters
ONE, PART, BELOW = "#1D4ED8", "#A9C0F2", "#EA9A4B"                             # the boxes for 1, for a part of 1, and for a number below zero


def line(deg):
    """The mirror through the axis z and the line at so many degrees."""
    a = math.radians(deg)
    return np.array(mirror((-math.sin(a), math.cos(a), 0)))


THREE = {"E": np.array(turn(1)), "C3": np.array(turn(3)), "C3^2": np.array(turn(3, k=2)), "s1": line(0), "s2": line(120), "s3": line(240)}
TWO = {n: m[:2, :2] for n, m in THREE.items()}                                  # the arrows x and y of ammonia
ATOM = {n: np.array([[float(MOVE[n][j] == i) for j in range(3)] for i in range(3)]) for n in SIX}          # the three hydrogen atoms
NINE = {n: np.kron(ATOM[n], THREE[n]) for n in SIX}                             # three arrows on each hydrogen atom
WATER = {"E": np.array(turn(1)), "C2": np.array(turn(2)), "sx": np.array(mirror((0, 1, 0))), "sy": np.array(mirror((1, 0, 0)))}
WATER_TEX = {"E": "E", "C2": "C_2", "sx": r"\sigma(xz)", "sy": r"\sigma(yz)"}
PATTERN = np.array([[1, 1, 1], [2, -1, -1], [0, 1, -1]]) / np.sqrt([[3], [6], [2]])          # the three patterns as rows, each of length 1
APART = {n: PATTERN @ ATOM[n] @ PATTERN.T for n in SIX}
SIGNS = {0.0: "0", 1.0: "1", 0.5: r"\tfrac12", 0.866: r"\tfrac{\sqrt3}{2}"}


def tex(v, digits=2):
    """A number for a label: a root of three stays a root."""
    size = round(abs(float(v)), 3)
    word = SIGNS.get(size) or f"{abs(float(v)):.{digits}f}"
    return ("-" if v < -1e-9 else "") + word


def matrix(c, at, m, cell=(0.62, 0.52), size="", heads=(), side=(), color="ink", shade=None, digits=2, columns=()):
    """A matrix with its middle at `at`. heads are labels over the columns and side labels left of the rows. shade(i, j) gives the fill of a
    box, and columns are the colours of the columns. Gives the half width with the brackets."""
    m = np.asarray(m, float)
    rows, cols = m.shape
    w, h = cell
    x0, y0 = at[0] - cols * w / 2, at[1] + rows * h / 2
    for i in range(rows):
        for j in range(cols):
            p = (x0 + (j + 0.5) * w, y0 - (i + 0.5) * h)
            fill = shade(i, j) if shade else None
            if fill:
                square(c, (p[0] - w / 2, p[1] - h / 2), (p[0] + w / 2, p[1] + h / 2), color=None, fill=fill)
            c.label(p, tex(m[i, j], digits), pos="center", size=size, color=columns[j] if columns else color)
    for s in (-1, 1):
        x = at[0] + s * (cols * w / 2 + 0.06)
        t = np.linspace(-1, 1, 21)
        c.path([(x + s * 0.13 * (1 - u * u) , at[1] + u * (rows * h / 2 + 0.05)) for u in t], color=color, width=1.0)
    for j, word in enumerate(heads):
        c.label((x0 + (j + 0.5) * w, y0 + 0.28), word, pos="center", size="small", color=columns[j] if columns else "mutedtext")
    for i, word in enumerate(side):
        c.label((x0 - 0.42, y0 - (i + 0.5) * h), word, pos="center", size="small", color="mutedtext")
    return cols * w / 2 + 0.2


def tiles(c, at, m, cell=0.4, blocks=0, heads=(), side=(), only=None):
    """A matrix as coloured boxes with its middle at `at`. blocks = k draws a stronger line after each k boxes. only(i, j) says which boxes keep
    their colour."""
    m = np.asarray(m, float)
    rows, cols = m.shape
    x0, y0 = at[0] - cols * cell / 2, at[1] + rows * cell / 2
    for i in range(rows):
        for j in range(cols):
            v = m[i, j]
            fill = "white" if abs(v) < 1e-9 or (only and not only(i, j)) else BELOW if v < 0 else ONE if v > 0.99 else PART
            square(c, (x0 + j * cell, y0 - (i + 1) * cell), (x0 + (j + 1) * cell, y0 - i * cell), color="light", fill=fill, width=0.4)
    for k in range(blocks, cols, blocks) if blocks else ():
        c.segment((x0 + k * cell, y0), (x0 + k * cell, y0 - rows * cell), color=DARK, width=0.8)
        c.segment((x0, y0 - k * cell), (x0 + cols * cell, y0 - k * cell), color=DARK, width=0.8)
    square(c, (x0, y0 - rows * cell), (x0 + cols * cell, y0), color=DARK, width=1.0)
    group = blocks or 1
    for j, word in enumerate(heads):
        c.label((x0 + (j + 0.5) * group * cell, y0 + 0.27), word, pos="center", size="small", color="mutedtext")
    for i, word in enumerate(side):
        c.label((x0 - 0.36, y0 - (i + 0.5) * group * cell), word, pos="center", size="small", color="mutedtext")
    return x0, y0


def frame(c, corner, cell, i, j, n, color=WRONG, width=1.8, pad=0.03, dash="solid"):
    """A frame round the block of n boxes that begins in the row i and the column j. corner is what tiles gave."""
    x, y = corner[0] + j * cell, corner[1] - i * cell
    square(c, (x - pad, y - n * cell - pad), (x + n * cell + pad, y + pad), color=color, width=width, dash=dash)


def ammonia(c, at, r, by=0.0, size=0.24, ring=(), letters=False, faint=False):
    """Ammonia from above, turned by some angle. ring has the numbers of the atoms with a ring, 0 for nitrogen and 1, 2, 3."""
    for a in PLACE:
        c.segment(at, polar(r, a + by, at), width=1.3, color="light" if faint else "ink")
    for k, a in enumerate(PLACE):
        p = polar(r, a + by, at)
        if faint:
            c.circle(p, size, color="muted", fill="white", width=0.8, dash="dashed")
        else:
            elements.atom(c, p, "H", size)
        if k + 1 in ring:
            c.circle(p, size + 0.1, color=RIGHT, width=1.8)
        if letters:
            c.text(polar(r + size + 0.26, a + by, at), str(k + 1), size="small", color="mutedtext")
    if not faint:
        elements.atom(c, at, "N", size * 1.25)
    if 0 in ring:
        c.circle(at, size * 1.25 + 0.1, color=RIGHT, width=1.8)


def pattern(c, at, values, r=0.8, big=0.42, places=False):
    """Three atoms with a number each: a filled blue ball for a number above zero, an open orange one for a number below, and the size tells how much."""
    for a in PLACE:
        c.segment(at, polar(r, a, at), color="light", width=1.0)
    for k, (a, v) in enumerate(zip(PLACE, values, strict=True)):
        p = polar(r, a, at)
        s = 0.1 if v == 0 else big * math.sqrt(abs(v) / 2)
        c.circle(p, s, color="muted" if v == 0 else TURN if v > 0 else MIRROR, fill="white" if v == 0 else tint(TURN, 0.72) if v > 0 else "white",
                 width=1.4, dash="dashed" if v < 0 else "solid")
        if v:
            c.label(p, f"{v:g}", pos="center", size="small")
        if places:
            c.text(polar(r + 0.62, a, at), str(k + 1), size="small", color="mutedtext")


def cross_axes(c, at, r, by=0.0, names=("x", "y"), color="muted", tail=0.35, dash="solid"):
    """Two thin axes in the plane, turned by some angle."""
    for k, word in enumerate(names):
        c.arrow(polar(tail * r, by + 90 * k + 180, at), polar(r, by + 90 * k, at), color=color, width=0.8, dash=dash)
        c.label(polar(r + 0.22, by + 90 * k, at), word, pos="center", size="small", color=color if color != "muted" else "mutedtext")


def arrows2(c, at, r, m, faint=False, names=("x", "y"), gap=0.26):
    """The arrows x and y after the 2 by 2 matrix m."""
    for j, (color, word) in enumerate(zip((X, Y), names, strict=True)):
        v = np.asarray(m, float)[:2, j]
        tip = (at[0] + r * v[0], at[1] + r * v[1])
        c.arrow(at, tip, color="muted" if faint else color, width=1.0 if faint else 2.0, dash="dashed" if faint else "solid")
        if word:
            c.label((at[0] + (r + gap) * v[0], at[1] + (r + gap) * v[1]), word, pos="center", size="small", color="mutedtext" if faint else color)


def spot3(p, v):
    """The place of a point (x, y, z) on the page when x points at the reader, y to the right and z up, with the view v = (turn, tilt, scale, at)."""
    return _spot((p[1], p[2], p[0]), *v)


def arrows3(c, v, m, r=1.0, start=(0, 0, 0), width=1.8, names=("x", "y", "z"), gap=0.24):
    """The arrows x, y, z after the matrix m as parts with their depth."""
    out = []
    o, _ = spot3(start, v)
    for j, (color, word) in enumerate(zip((X, Y, Z), names, strict=True)):
        d = np.asarray(m, float)[:, j]
        tip, z = spot3(np.asarray(start) + r * d, v)
        out.append((z + 3, lambda tip=tip, color=color: c.arrow(o, tip, color=color, width=width)))
        if word:
            end, _ = spot3(np.asarray(start) + (r + gap / v[2]) * d, v)
            out.append((z + 9, lambda end=end, word=word, color=color: c.label(end, word, pos="center", size="small", color=color)))
    return out


def water(c, at, s=1.0, size=0.26):
    """Water in the plane of the page: y to the right and z up. The oxygen atom is at the top, and `at` is the middle of the picture."""
    o, h1, h2 = (at[0], at[1] + 0.3 * s), (at[0] - 0.76 * s, at[1] - 0.29 * s), (at[0] + 0.76 * s, at[1] - 0.29 * s)
    for h in (h1, h2):
        c.segment(o, h, width=1.3)
    for h in (h1, h2):
        elements.atom(c, h, "H", size)
    elements.atom(c, o, "O", size * 1.25)
    return o, h1, h2


def check():
    for q in SIX:
        for r in SIX:
            for s in (THREE, TWO, ATOM, NINE, APART):
                assert np.allclose(s[q] @ s[r], s[then(q, r)], atol=1e-6)
        assert np.allclose(APART[q][1:, 1:], TWO[q], atol=1e-6) and abs(APART[q][0, 0] - 1) < 1e-9 and np.allclose(APART[q][0, 1:], 0)
    assert [round(np.trace(ATOM[n])) for n in SIX] == [3, 0, 0, 1, 1, 1] and [round(np.trace(TWO[n])) for n in SIX] == [2, -1, -1, 0, 0, 0]
    assert tex(-0.5) == r"-\tfrac12" and tex(math.sqrt(3) / 2) == r"\tfrac{\sqrt3}{2}" and tex(0.7660) == "0.77" and tex(-1) == "-1"
    assert moved("abc", "C3") == "cab"
    print("the matrices of Chapter 5: checked")


__all__ = ["APART", "ATOM", "BELOW", "DARK", "IMPROPER", "INV", "INVERSION", "MIRROR", "NINE", "ONE", "PAPER", "PART", "PATTERN", "PLACE", "RIGHT", "SAME", "SHADE",
           "SIX", "TEX", "THREE", "TURN", "TWO", "WATER", "WATER_TEX", "WRONG", "X", "Y", "Z", "ammonia", "around", "arrows2", "arrows3", "colour", "cross", "cross_axes",
           "flat", "frame", "hook", "improper", "line", "mark", "matrix", "moved", "page", "pattern", "polar", "spot3", "square", "tex", "then", "tiles",
           "tint", "turn", "water"]

if __name__ == "__main__":
    check()
