"""Shared by the figures of S14: the colours of the volume, two atoms and their curve of energy, the dots and lines of the
electron pairs, and tables with a picture in each cell.

Plus is red and minus is blue, as in S13, and the sign stands in the ball. A shared pair and a lone pair have two colours,
and a lone pair is always at one atom, so colour is never the only sign. The four kinds of structure have one colour and one
pattern each in the whole volume. Energies are in eV for one bond, distances in pm.
"""

import math

import numpy as np
from chb.figlib import FILL, elements, tint

PLUS, MINUS = "#BE123C", "#1D4ED8"
PULL, PUSH = "#1D4ED8", "#B3471B"                  # a force to the other atom, a force away from it, as in P1
MARK = "#0F6868"                                   # a line or a word that is not a thing
SHARED, LONE = "#0F6868", "#B45309"                # a pair that two atoms hold, a pair of one atom
IONIC, METALLIC, GIANT, MOLECULAR = "#B45309", "#0D9488", "#4B5563", "#1D4ED8"
STRUCTURES = {"ionic": IONIC, "metallic": METALLIC, "giant": GIANT, "molecular": MOLECULAR}


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def badge(c, x, y, kind, w=0.62, h=0.42):
    """The sign of a kind of structure, with its middle at (x, y): plus and minus in turn, stripes, a net, or two pieces
    that do not touch."""
    colour = STRUCTURES[kind]
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.05, color=colour, width=0.9, fill=tint(colour, 0.86))
    if kind == "ionic":
        for i in range(3):
            for j in range(2):
                q, s = (x + 0.29 * w * (i - 1), y + 0.4 * h * (j - 0.5)), 0.045
                c.segment((q[0] - s, q[1]), (q[0] + s, q[1]), color=colour, width=0.8)
                if (i + j) % 2:
                    c.segment((q[0], q[1] - s), (q[0], q[1] + s), color=colour, width=0.8)
    elif kind == "metallic":
        for i in range(4):
            u = x - 0.3 * w + 0.2 * w * i
            c.segment((u - 0.09, y - 0.32 * h), (u + 0.09, y + 0.32 * h), color=colour, width=0.8)
    elif kind == "giant":
        for i in (-1, 0, 1):
            c.segment((x + 0.25 * w * i, y - h / 2), (x + 0.25 * w * i, y + h / 2), color=colour, width=0.8)
        c.segment((x - w / 2, y), (x + w / 2, y), color=colour, width=0.8)
    else:
        for i in (-1, 1):
            q = x + 0.23 * w * i
            c.segment((q - 0.07, y - 0.04), (q + 0.07, y + 0.04), color=colour, width=0.8)
            for s in (-1, 1):
                c.circle((q + 0.07 * s, y + 0.04 * s), 0.05, color=colour, fill=colour, width=0.3)


def morse(length, depth, width):
    """The energy in eV of two atoms at d pm: lowest at length with -depth, and zero far away. width is in 1/pm."""
    return lambda d: depth * ((1 - math.exp(-width * (d - length))) ** 2 - 1)


def well(f, energy, d0, d1, colour=MARK, length=None, dash="solid", marks=True, n=400):
    """An energy curve in the Frame f, from d0 to d1 pm, cut where it leaves the frame at the top, with the dashed line of
    zero. With length the lowest point has its dot, a thin line down to the axis and an arrow up to zero, the depth. Gives
    the energy at length."""
    c = f.c
    c.path([f(f.xr[0], 0), f(f.xr[1], 0)], color="muted", width=0.7, dash="dashed")
    ds = [d for d in np.linspace(d0, d1, n + 1) if energy(d) <= f.yr[1]]
    f.curve((ds, [energy(d) for d in ds]), color=colour, dash=dash)
    if length is None:
        return None
    low = energy(length)
    if marks:
        c.path([f(length, low), f(length, f.yr[0])], color="muted", width=0.6, dash="dashed")
        c.arrow(f(length, low), f(length, 0), width=1.0)
    f.point(length, low, color=colour)
    return low


def two_atoms(c, x, y, d, symbols=("H", "H"), scale=0.012, r=(53.0, 53.0), force=0.0, colour=MARK):
    """Two atoms with their nuclei d pm apart and the middle at (x, y): clouds as pale discs of the radius r in pm, nuclei
    as red dots. scale is cm for 1 pm. force is the length of the arrows: more than 0 when the atoms pull on each other,
    less than 0 when they push. symbols are written under the clouds, or None."""
    at = [(x + s * scale * d / 2, y) for s in (-1, 1)]
    for p, q in zip(at, r, strict=True):
        c.circle(p, scale * q, fill=tint(colour, 0.8), color=None, layer=FILL)
    for p, q in zip(at, r, strict=True):
        c.circle(p, scale * q, color=colour, width=0.7)
        c.circle(p, 0.06, color=PLUS, fill=PLUS, width=0.3)
    if force:
        for p, s in zip(at, (-1, 1), strict=True):
            c.arrow(p, (p[0] - s * force, y), color=PULL if force > 0 else PUSH, width=1.6)
    if symbols:
        for p, q, t in zip(at, r, symbols, strict=True):
            c.label((p[0], y - scale * q), rf"\mathrm{{{t}}}", pos="below", gap=2)


def _gaps(used, n):
    """n directions in degrees that stand as far from the used ones, and from each other, as they can."""
    if not used:
        return [90.0 + 360.0 * k / n for k in range(n)]
    used = sorted(a % 360 for a in used)
    room = [(a, (b - a) % 360 or 360.0) for a, b in zip(used, used[1:] + used[:1], strict=True)]
    count = [0] * len(room)
    for _ in range(n):
        k = max(range(len(room)), key=lambda i: (round(room[i][1] / (count[i] + 1), 6), -i))
        count[k] += 1
    return [a + g * (j + 1) / (m + 1) for (a, g), m in zip(room, count, strict=True) for j in range(m)]


def pair(c, p, angle, colour, gap=0.075, r=0.045, cross=0):
    """Two electrons at p, side by side across the direction `angle`. cross draws one (1) or both (2) as a cross, for the
    electrons of the other atom."""
    a = math.radians(angle + 90)
    for k, s in enumerate((-1, 1)):
        q = (p[0] + s * gap * math.cos(a), p[1] + s * gap * math.sin(a))
        if k < cross:
            for t in (45, 135):
                u = (1.15 * r * math.cos(math.radians(t)), 1.15 * r * math.sin(math.radians(t)))
                c.segment((q[0] - u[0], q[1] - u[1]), (q[0] + u[0], q[1] + u[1]), color=colour, width=1.0)
        else:
            c.circle(q, r, color=colour, fill=colour, width=0.3)


def lewis(c, mol, at=(0.0, 0.0), bond=1.15, shared="line", rings=False, lone=True, cross=False, count=False):
    """The outer electrons of a molecule from its record (chb.figlib.molecules.structure), with the first atom at `at`. shared="line"
    draws each shared pair as a line, shared="dots" as two dots. Shared and lone pairs have their two colours. rings=True
    draws a circle round each atom through its pairs, so that the reader can count eight in one circle and two in that of
    H. cross=True draws in each shared pair one electron as a cross. count=True writes the count beside the circle. Gives
    the places of the atoms and the number of electrons around each."""
    full = mol.with_hydrogens(None)
    first = np.asarray(full.xy[0], float)
    place = [np.asarray(at, float) + bond * (np.asarray(p, float) - first) for p in full.xy]
    used, total = [[] for _ in place], [0] * len(place)
    for b in full.bonds:
        if b.order not in (1, 2, 3):
            raise ValueError(f"{mol.smiles}: a bond that is no whole number of pairs")
        p, q, k = place[b.a], place[b.b], int(b.order)
        v = (q - p) / math.hypot(*(q - p))
        w, turn = np.array([-v[1], v[0]]), math.degrees(math.atan2(v[1], v[0]))
        used[b.a].append(turn)
        used[b.b].append(turn + 180)
        for i in (b.a, b.b):
            total[i] += 2 * k
        for j in range(k):
            s = j - (k - 1) / 2
            if shared == "line":
                c.segment(p + 0.25 * v + 0.1 * s * w, q - 0.25 * v + 0.1 * s * w, color=SHARED, width=1.1)
            else:
                pair(c, (p + q) / 2 + 0.17 * s * v, turn, SHARED, cross=int(cross))
    for i, (atom, p) in enumerate(zip(full.atoms, place, strict=True)):
        free = full._free(i)
        if free % 2:
            raise ValueError(f"{mol.smiles}: an electron without a partner; draw it by hand")
        total[i] += free
        if lone:
            for t in _gaps(used[i], free // 2):
                a = math.radians(t)
                pair(c, (p[0] + 0.27 * math.cos(a), p[1] + 0.27 * math.sin(a)), t, LONE)
        if rings:
            c.circle(p, 0.66 * bond, color=elements.word_colour(atom.symbol), width=0.6, dash="dashed")
        c.label(p, rf"\mathrm{{{atom.symbol}}}", pos="center", color=elements.word_colour(atom.symbol))
        if count:
            t = math.radians((_gaps(used[i], 1)[0] if used[i] else 90) + (0 if rings else 180))
            far = 0.66 * bond + 0.18
            c.label((p[0] + far * math.cos(t), p[1] + far * math.sin(t)), str(total[i]), pos="center", color="mutedtext", size="footnotesize")
    return place, total


def table(c, x, y, widths, rows, heads=None, high=0.8, head=0.55, colours=None):
    """A table with its upper left corner at (x, y), in centimetres. A cell is a word, a formula between dollars, None, or a
    function (c, x, y) that draws round the middle of the cell. high is the height of the rows, or a list. colours tints
    whole rows. Gives the y of the lower edge."""
    high = [high] * len(rows) if isinstance(high, int | float) else list(high)
    left = [x + sum(widths[:k]) for k in range(len(widths))]
    end, top = x + sum(widths), y

    def put(cell, u, v):
        if cell is None:
            return
        if callable(cell):
            cell(c, u, v)
        elif cell.startswith("$"):
            c.label((u, v), cell.strip("$"), pos="center")
        else:
            c.label((u, v), r"\strut " + cell, pos="center", math=False)

    if heads:
        c.path([(x, y), (end, y), (end, y - head), (x, y - head)], closed=True, color=None, fill=tint("#6B7280", 0.86), layer=FILL)
        for t, u, w in zip(heads, left, widths, strict=True):
            put(t, u + w / 2, y - head / 2)
        y -= head
    for k, (row, h) in enumerate(zip(rows, high, strict=True)):
        if colours and colours[k]:
            c.path([(x, y), (end, y), (end, y - h), (x, y - h)], closed=True, color=None, fill=tint(colours[k], 0.9), layer=FILL)
        for t, u, w in zip(row, left, widths, strict=True):
            put(t, u + w / 2, y - h / 2)
        y -= h
        c.segment((x, y), (end, y), color="muted", width=0.5)
    c.rounded_rect(x, y, end, top, 0.05, color="muted", width=0.8)
    return y


__all__ = ["GIANT", "IONIC", "LONE", "MARK", "METALLIC", "MINUS", "MOLECULAR", "PLUS", "PULL", "PUSH", "SHARED", "STRUCTURES", "badge", "lewis",
           "morse", "page", "pair", "table", "two_atoms", "well"]
