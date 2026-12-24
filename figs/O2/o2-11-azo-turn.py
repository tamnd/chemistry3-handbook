"""O2, Chapter 11, fig:dzn-azo-turn, the still picture: the two forms of azobenzene and the pass between them. The moving picture is interactive/azo-turn.

Lengths and angles: N=N 1.25 Å, C-N 1.42 Å, C-C 1.39 Å, C-H 1.08 Å; angle C-N=N 114° (trans, flat) and 122° (cis, with the bridge twisted by 10° and each ring by 55°)."""

import math

import numpy as np
from _o2 import page
from _o2_11 import CENTRE, GREY, IN, OUT, arrow, axes, heading, say, smooth

from chb.figlib import FULL, elements, figure

H = 3.5
SIZE = {"C": 0.21, "N": 0.21, "H": 0.13}


def unit(v):
    return v / np.linalg.norm(v)


def around(axis, degrees):
    """The matrix of a turn around an axis."""
    a, t = unit(np.asarray(axis, float)), math.radians(degrees)
    k = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + math.sin(t) * k + (1 - math.cos(t)) * k @ k


def molecule(torsion, corner, twist):
    """The atoms and bonds of azobenzene. torsion is the angle C-N=N-C, 180 for the trans form."""
    n = [np.zeros(3), np.array([1.25, 0.0, 0.0])]
    atoms, bonds = [("N", n[0]), ("N", n[1])], [(0, 1)]
    for i, side in ((0, -1), (1, 1)):
        t = math.radians(180 - corner)
        d = np.array([side * math.cos(t), math.sin(t), 0.0])
        turn = around((1, 0, 0), side * torsion / 2)
        d, flat = turn @ d, turn @ np.array([-side * math.sin(t), math.cos(t), 0.0])
        flat = around(d, twist) @ flat
        first = len(atoms)
        middle = n[i] + (1.42 + 1.39) * d
        for k in range(6):
            a = math.radians(60 * k)
            atoms.append(("C", middle - 1.39 * (math.cos(a) * d + math.sin(a) * flat)))
        bonds.append((i, first))
        bonds += [(first + k, first + (k + 1) % 6) for k in range(6)]
        for k in range(1, 6):
            a = math.radians(60 * k)
            bonds.append((first + k, len(atoms)))
            atoms.append(("H", middle - 2.47 * (math.cos(a) * d + math.sin(a) * flat)))
    return atoms, bonds


def draw(c, atoms, bonds, x, y, turn, scale=0.44):
    p = np.array([a[1] for a in atoms])
    p = (p - p.mean(axis=0)) @ turn.T * scale
    items = [(p[i][2] + 1e-3, "atom", i) for i in range(len(p))] + [((p[i][2] + p[j][2]) / 2, "bond", (i, j)) for i, j in bonds]
    for _, kind, i in sorted(items, key=lambda q: q[0]):
        if kind == "bond":
            c.segment(p[i[0]][:2] + (x, y), p[i[1]][:2] + (x, y), color=GREY, width=2.6)
        else:
            elements.atom(c, p[i][:2] + (x, y), atoms[i][0], SIZE[atoms[i][0]], show="none")


@figure("o2-11-azo-turn", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: two molecules of azobenzene as balls. Above, the trans form, long and flat, the two rings far apart. Below, the cis form, bent at the two nitrogen atoms, the rings close together and turned. An arrow down has the words ultraviolet light, an arrow up the words visible light, or time. "
            "Right: a line of energy with the trans form at 0, the cis form at 50 and the pass between them at about 150 kJ/mol.")
def turned(c):
    page(c, FULL, H)
    flat = molecule(180, 114, 0)
    d = flat[0][5][1] - flat[0][16][1]                                     # from one end of the molecule to the other
    lie = around((0, 0, 1), -math.degrees(math.atan2(d[1], d[0])))
    heading(c, 0.2, 8.5, "trans", CENTRE, pos="right")
    draw(c, *flat, 3.6, 7.2, around((1, 0, 0), -18) @ lie)
    heading(c, 0.2, 3.0, "cis", OUT, pos="right")
    draw(c, *molecule(10, 122, 55), 3.6, 1.75, around((1, 0, 0), -10) @ around((0, 1, 0), 12))
    arrow(c, (2.6, 5.55), (2.6, 4.15), colour=IN, width=1.5)
    say(c, 2.4, 5.05, "ultraviolet", IN, pos="left")
    say(c, 2.4, 4.6, "light", IN, pos="left")
    arrow(c, (4.4, 4.15), (4.4, 5.55), colour=OUT, width=1.5)
    say(c, 4.6, 5.05, "visible light,", OUT, pos="right")
    say(c, 4.6, 4.6, "or time", OUT, pos="right")
    axes(c, 8.2, 1.3, 13.2, 8.4, across="", up="energy, in kJ/mol")
    y = lambda e: 1.9 + 0.036 * e
    c.curve(smooth([(8.6, y(0)), (9.3, y(0)), (10.9, y(150)), (12.3, y(50)), (12.9, y(50))]), color="ink", width=1.8)
    for e in (50, 150):
        c.segment((8.2, y(e)), ({50: 12.2, 150: 10.6}[e], y(e)), color="light", width=0.7)
    for e in (0, 50, 150):
        say(c, 8.05, y(e), str(e), pos="left")
    say(c, 9.2, y(0) - 0.3, "trans", CENTRE)
    say(c, 12.6, y(50) - 0.32, "cis", OUT)
    say(c, 10.9, y(150) + 0.35, "the pass")
    say(c, 10.7, 0.85, "the turn around N=N")
