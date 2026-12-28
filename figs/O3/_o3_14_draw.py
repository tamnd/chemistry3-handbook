"""Shared drawing for the figures of Chapter 14 of O3: the cage of seven carbon atoms from its places in space, and the two models A and B.
Words, axes, levels and bars come from Chapter 2.

    q = cage(c, places("norbornane"), (3, 2), 0.9, guests=[(1, 9, "X", OUT)])       # X on C2, on the side of the handle (exo)
    q[5]                                                                            # where C6 stands on the page

The colours: model A is blue-grey with a solid line, model B is brown with a dashed line, the leaving group is OUT, the bond that helps is HELP.
"""

import math

import numpy as np
from _o3 import CENTRE, GREY, IN, LINES, MODELS, OUT, POINT, POOR, RICH, STRUT, computed, cross, hook, kill, leave, measured, model, page, put, state, tag, tint, two
from _o3_02_draw import axes, balls, bar, bond_letters, frame, level, lines, rise, words
from _o3_03_draw import drop
from _o3_14 import CAGE, facing
from _o3_ideas import box, card, link, point

from chb.figlib import BACK, FILL, FULL, elements, figure, molecules

A, B = MODELS["A"], MODELS["B"]
HELP = "#0F6868"                                    # the pair of the bond from C1 to C6, and C6 itself where it matters
PASS, VALLEY = "#B45309", "#0F6868"                 # evidence about a pass, evidence about a valley
EXO, ENDO = 9, 8                                    # the hydrogen atoms on C2 of norbornane, by their index
TURN, TILT = 20, 26


def turned(p, turn=TURN, tilt=TILT):
    """A place after a turn round the line that goes up and a tilt round the line to the right."""
    a, b = math.radians(turn), math.radians(tilt)
    x, y, z = np.asarray(p, float)
    x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
    return np.array([x, y * math.cos(b) - z * math.sin(b), y * math.sin(b) + z * math.cos(b)])


def strokes(c, parts, gap=0.11):
    """Straight lines on the page with a depth at each end; where two of them cross, the one behind has a gap."""
    holes = [[] for _ in parts]
    for a in range(len(parts)):
        for b in range(a):
            p, r = parts[a][0], parts[a][1] - parts[a][0]
            u, v = parts[b][0], parts[b][1] - parts[b][0]
            n = r[0] * v[1] - r[1] * v[0]
            if abs(n) < 1e-9:
                continue
            w = u - p
            t, k = (w[0] * v[1] - w[1] * v[0]) / n, (w[0] * r[1] - w[1] * r[0]) / n
            if not (0.03 < t < 0.97 and 0.03 < k < 0.97):
                continue
            za, zb = (parts[m][2] + x * (parts[m][3] - parts[m][2]) for m, x in ((a, t), (b, k)))
            m, x, d = (a, t, r) if za < zb else (b, k, v)
            half = gap / np.linalg.norm(d) / max(0.35, abs(n) / np.linalg.norm(r) / np.linalg.norm(v))
            holes[m].append((x - half, x + half))
    for (p, r, _, _, ink, width, dash), cut in zip(parts, holes, strict=True):
        start = 0.0
        for a, b in [*sorted(cut), (1.0, 1.0)]:
            if a > start + 0.02:
                c.segment(p + start * (r - p), p + min(a, 1.0) * (r - p), color=ink, width=width, dash=dash)
            start = max(start, b)


def cage(c, atoms, at, scale, turn=TURN, tilt=TILT, bonds=CAGE, dots=(), guests=(), names="1234567", plus=None, colour="ink", width=1.7, bold=(), off=0.27, spots=(), dot=HELP, reach=1.55, nudge=None):
    """The frame of the seven carbon atoms as lines; a line in front cuts the one behind it. atoms are places in angstroms with C1 at the
    index 0, with or without the symbol of the element in front. dots are pairs of atoms with a dotted line. guests are (carbon atom, atom whose
    direction the bond takes, letters, colour). names are the numbers beside the atoms, plus is the atom with a plus sign, bold are bonds
    in the colour HELP, spots are (atom, colour), nudge moves the number of an atom: {number: (x, y)}. Gives the places on the page."""
    xyz = [a[1:] if isinstance(a[0], str) else a for a in atoms]
    q = [turned(p, turn, tilt) for p in xyz]
    s = [np.asarray(at, float) + scale * p[:2] for p in q]
    parts = []                                      # (place, place, depth, depth, colour, width, dash)
    for i, j in bonds:
        strong = (i, j) in bold or (j, i) in bold
        parts.append((s[i], s[j], q[i][2], q[j][2], HELP if strong else colour, width + (1.2 if strong else 0), "solid"))
    for i, j in dots:
        parts.append((s[i], s[j], q[i][2], q[j][2], dot, width + 0.3, "dotted"))
    ends = []
    for i, h, text, ink in guests:
        d = np.asarray(xyz[h], float) - np.asarray(xyz[i], float)
        e = turned(np.asarray(xyz[i]) + d / np.linalg.norm(d) * reach, turn, tilt)
        end = np.asarray(at, float) + scale * e[:2]
        parts.append((s[i], end, q[i][2], e[2], ink, width, "solid"))
        ends.append((end, text, ink))
    c.fixed = 1.0
    strokes(c, parts)
    for end, text, ink in ends:
        bond_letters(c, end, text, 0.2, ink)
    for i, ink in spots:
        c.circle(s[i], 0.11, fill=ink, color=ink, width=0.5, layer=6)
    middle = np.mean(s[:7], axis=0)
    for i, t in enumerate(names):
        if t == " ":
            continue
        u = s[i] - middle
        u = u / (np.linalg.norm(u) or 1.0)
        words(c, *(s[i] + (np.array(nudge[i + 1]) if nudge and i + 1 in nudge else off * u)), t, "mutedtext")
    if plus is not None:
        u = s[plus] - middle
        u = u / (np.linalg.norm(u) or 1.0)
        sign(c, *(s[plus] + (off + 0.4 if names[plus:plus + 1].strip() else off + 0.05) * u))
    return s


OPEN = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (0, 6), (3, 6))


def ion(c, kind, at, scale=0.9, names="1234567", colour="ink", plus=True, **kw):
    """The ion with the bond C1 to C2 at the bottom and C6 toward the reader. kind is "left" (C6 bonded to C1, plus sign on C2), "right"
    (its mirror image) or "bridge" (C6 over the middle, with dotted lines, and no plus sign on one atom)."""
    if kind == "bridge":
        return cage(c, facing("bridged"), at, scale, -8, -32, OPEN, ((0, 5), (1, 5)), names=names, colour=colour, nudge={4: (0.27, 0.12), 5: (0, 0.27), 6: (0.27, 0.05)}, **kw)
    m = kind == "right"
    s = -1 if m else 1
    return cage(c, facing("held-250", m), at, scale, -8 * s, -32, (*OPEN, (1 if m else 0, 5)), names=names, colour=colour, plus=(0 if m else 1) if plus else None,
                nudge={4: (0.27 * s, 0.12), 5: (0, 0.27), 6: (-0.27 * s, 0.07)}, **kw)


def sign(c, x, y, r=0.17, colour=POOR):
    """A plus sign in a ring."""
    c.circle((x, y), r, fill="white", color=colour, width=0.9, layer=6)
    c.segment((x - 0.6 * r, y), (x + 0.6 * r, y), color=colour, width=1.2, layer=7)
    c.segment((x, y - 0.6 * r), (x, y + 0.6 * r), color=colour, width=1.2, layer=7)


def grid(c, x, y, wide, table, high=0.6, head=0.6, line=0.4, inks=None, rule=True):
    """A table with its left upper corner at (x, y). wide are the widths of the columns, table is a list of rows, and a cell is a string or
    a list of lines. high is the height of a row, or one height for each row after the head; inks are the colours of the columns. Gives
    the middle of each row."""
    n = len(table)
    high = [head] + (list(high) if isinstance(high, (list, tuple)) else [high] * (n - 1))
    right = x + sum(wide)
    c.rounded_rect(x, y - head, right, y, 0.05, fill=tint(GREY, 0.86), color=None, layer=FILL)
    top, spots = y, []
    for k, row in enumerate(table):
        m = top - high[k] / 2
        left = x
        for j, cell in enumerate(row):
            cell = [cell] if isinstance(cell, str) else cell
            for i, t in enumerate(cell):
                if t:
                    words(c, left + 0.12, m + line * ((len(cell) - 1) / 2 - i), t, (inks or {}).get(j, "ink") if k or j else "ink", pos="right")
            left += wide[j]
        top -= high[k]
        spots.append(m)
        if rule:
            c.segment((x, top), (right, top), color="muted" if k else GREY, width=0.5 if k else 0.9)
    return spots


def ring6(c, x, y, r, first=0, colour="ink"):
    """Benzene as one of its two drawings: first is the bond with which the double lines begin."""
    p = [(x + r * math.cos(math.radians(90 + 60 * k)), y + r * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    for k in range(6):
        a, b = np.array(p[k]), np.array(p[(k + 1) % 6])
        c.segment(a, b, color=colour, width=1.7)
        if k % 2 == first:
            n = np.array([x, y]) - (a + b) / 2
            n = 0.13 * n / np.linalg.norm(n)
            c.segment(a + n + 0.14 * (b - a), b + n - 0.14 * (b - a), color=colour, width=1.7)


def curve(c, at, xs, ys, room, colour="ink", width=1.6, dash="solid", layer=3):
    """A curve through the points, cut at the lower and the upper end of the room."""
    run = []
    for x, y in zip(xs, ys, strict=True):
        if room[0] - 1e-9 <= y <= room[1] + 1e-9:
            run.append(at(x, y))
            continue
        if len(run) > 1:
            c.path(run, color=colour, width=width, dash=dash, layer=layer)
        run = []
    if len(run) > 1:
        c.path(run, color=colour, width=width, dash=dash, layer=layer)


def hill(c, x0, x1, start, top, end, colour="ink", width=1.6, dash="solid", bend=0.5):
    """A smooth way over one pass: from the height start at x0 over top to end at x1."""
    t = np.linspace(0, 1, 61)
    m = bend
    y = np.where(t < m, start + (top - start) * np.sin(np.clip(t / m, 0, 1) * math.pi / 2) ** 2, end + (top - end) * np.sin(np.clip((1 - t) / (1 - m), 0, 1) * math.pi / 2) ** 2)
    c.path(list(zip(x0 + (x1 - x0) * t, y, strict=True)), color=colour, width=width, dash=dash)


__all__ = ["A", "B", "BACK", "CENTRE", "ENDO", "EXO", "FILL", "FULL", "GREY", "HELP", "IN", "LINES", "MODELS", "OUT", "PASS", "POINT", "OPEN", "POOR", "RICH", "STRUT", "TILT", "TURN",
           "VALLEY", "axes", "balls", "bar", "bond_letters", "box", "cage", "card", "computed", "cross", "curve", "drop", "elements", "figure", "frame", "grid", "hill", "hook", "ion", "kill", "leave",
           "level", "lines", "link", "math", "measured", "model", "molecules", "np", "page", "point", "put", "rise", "ring6", "sign", "state", "strokes", "tag", "tint", "turned", "two", "words"]
