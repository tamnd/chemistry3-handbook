"""Shared by the figures of Chapter 9 of B1: an enzyme with a pocket in front and a second seat at its back, the brake, the laws with a brake, and
the two crystals with a medicine.

    seats(c, 3.0, 2.0, 0.5, turn=90)                    # empty; the pocket looks up
    seats(c, 3.0, 2.0, 0.5, 90, "S", back=True)         # a substrate in the pocket and a brake on the second seat
    rod(c, 3.0, 2.0, 0.5, "I", turn=20)                 # a brake free in the water, for an enzyme of radius 0.5
    same(s, i), other(s, i)                             # the share of the highest rate, with s = [S]/K_M and i = [I]/K_I

The substrate is a violet rod. The brake is orange with a white dot, so that it reads in grey too: a rod for the same seat, a wedge for another seat."""

import csv
import math
from pathlib import Path

import numpy as np
from _b1 import PROTEIN, tint
from _b1_03 import CUT, bond, write
from _b1_08 import _capsule, _turn

SUBSTRATE, BRAKE = "#7C3AED", "#C2410C"
FREE = "#6B7280"                                          # the curve of an enzyme without a brake
KM_1913, KI_1913 = 16.7, {"fructose": 58.8, "glucose": 91.0}                              # mmol/L, the numbers of Michaelis and Menten
# Three tubes of 1913 with 83.3 mmol/L of sucrose: minutes, and the change of the angle in degrees, alone, with glucose and with fructose
RUNS_1913 = ((0.5, 0.026, 0.022, 0.022), (10, 0.363, 0.305, 0.315), (20, 0.693, 0.568, 0.580), (30, 1.019, 0.808, 0.802))
DATA = Path(__file__).resolve().parents[2] / "data/B1/two-medicines/extract"


def same(s, i=0.0):
    """The share of the highest rate with a brake on the seat of the substrate."""
    return s / (1 + i + s)


def other(s, i=0.0):
    """The share of the highest rate with a brake on another seat, which stops the work."""
    return s / (1 + s) / (1 + i)


def rod(c, x, y, r, kind="S", turn=0.0, colour=None):
    """A guest for the pocket of an enzyme of radius r: "S" the substrate, "I" the brake."""
    ink = colour or (SUBSTRATE if kind == "S" else BRAKE)
    c.polygon(_turn(_capsule(-0.5 * r, 0.5 * r, 0.25 * r), x, y, turn), fill=ink, color="white", width=0.4)
    if kind == "I":
        c.circle((x, y), 0.1 * r, n=20, fill="white", color=None)


def _wedge(r):
    return [(-1.18 * r, 0.3 * r), (-1.18 * r, -0.3 * r), (-0.93 * r, -0.3 * r), (-0.52 * r, 0.0), (-0.93 * r, 0.3 * r)]


def wedge(c, x, y, r, turn=0.0):
    """The brake for the second seat; (x, y) is the middle of its enzyme, also when it swims free."""
    c.polygon(_turn(_wedge(r), x, y, turn), fill=BRAKE, color="white", width=0.4)
    q = _turn([(-0.9 * r, 0.0)], x, y, turn)[0]
    c.circle(q, 0.1 * r, n=20, fill="white", color=None)


def seats(c, x, y, r, turn=90, kind=None, back=None, colour=PROTEIN, k=0.62, width=0.9):
    """An enzyme with a pocket along `turn`. back: None for no second seat, False for an empty one, True for one with its brake."""
    w, deep = 0.34 * r, -0.12 * r
    edge = math.asin(w / r)
    if back is None:
        t = np.linspace(edge, 2 * math.pi - edge, 60)
        p = [(r * math.cos(u), r * math.sin(u)) for u in t]
    else:
        e = math.asin(0.3)
        p = [(r * math.cos(u), r * math.sin(u)) for u in np.linspace(edge, math.pi - e, 30)] + [(-0.5 * r, 0.0)]
        p += [(r * math.cos(u), r * math.sin(u)) for u in np.linspace(math.pi + e, 2 * math.pi - edge, 30)]
    p += [(deep + w - w * math.cos(u), -w * math.sin(u)) for u in np.linspace(math.pi / 2, -math.pi / 2, 16)]
    c.polygon(_turn(p, x, y, turn), fill=tint(colour, k), color=colour, width=width)
    if back:
        wedge(c, x, y, r, turn)
    if kind:
        a = math.radians(turn)
        rod(c, x + 0.42 * r * math.cos(a), y + 0.42 * r * math.sin(a), r, kind, turn)


def star(c, x, y, r=0.17):
    """The label: a small yellow star."""
    c.polygon([(x + (r if k % 2 == 0 else 0.45 * r) * math.sin(math.pi * k / 5), y + (r if k % 2 == 0 else 0.45 * r) * math.cos(math.pi * k / 5)) for k in range(10)],
              fill="#FACC15", color="#713F12", width=0.9)


def atoms(name):
    """The atoms of an extract of data/B1/two-medicines: [(chain, residue, number, atom, element, place in Å)]."""
    return [(q["chain"], q["residue"], int(q["number"]), q["atom"], q["element"], np.array([float(q["x"]), float(q["y"]), float(q["z"])]))
            for q in csv.DictReader((DATA / f"{name}.csv").open())]


BACKBONE = ("N", "C", "O")                                # left out in the pictures: only the side chains are drawn, from the α carbon on
COPIED = ("O1A", "O1B", "C1", "C2", "C3", "O3", "C4", "C5", "O5", "C6", "C7")             # the part of the statin that repeats the half finished stage


def turned(place, turn, tilt):
    """A place after a turn about the upright line and a tilt, as chbSpace.place does it."""
    a, b = math.radians(turn), math.radians(tilt)
    x, y, z = place
    u, w = x * math.cos(a) + z * math.sin(a), z * math.cos(a) - x * math.sin(a)
    return np.array([u, y * math.cos(b) - w * math.sin(b), y * math.sin(b) + w * math.cos(b)])


def crystal(c, parts, marks=(), r=0.13, width=2.2):
    """Sticks and balls from the back to the front. parts: [(places on the page with height, elements, colour of the carbon atoms, width)]. marks: pairs of
    places for a dashed line."""
    paint = []
    for at, elements, ink, w in parts:
        n = len(at)
        for i in range(n):
            for j in range(i + 1, n):
                if elements[i][1] is not None and np.linalg.norm(elements[i][1] - elements[j][1]) < 1.95:
                    paint.append(((at[i][2] + at[j][2]) / 2 - 0.01, "line", at[i][:2], at[j][:2], ink, w))
        for p, (kind, _) in zip(at, elements):
            fill = {"N": "#1D4ED8", "O": "#C81E1E", "F": "#65A30D"}.get(kind)
            if fill:
                paint.append((p[2], "ball", p[:2], None, fill, r))
    for p, q, ink in marks:
        paint.append(((p[2] + q[2]) / 2, "mark", p[:2], q[:2], ink, 1.1))
    for _, what, p, q, ink, w in sorted(paint, key=lambda e: e[0]):
        if what == "line":
            c.segment(p, q, color="white", width=w + 1.6)
            c.segment(p, q, color=ink, width=w)
        elif what == "mark":
            c.segment(p, q, color=ink, width=w, dash="densely dashed")
        else:
            c.circle(p, w, fill=ink, color="white", width=0.6)


def view(name, rows, middle, ligand):
    """The side chains of an extract, turned by `rows`, in Å with `middle` = (residue, atoms) at the origin: [(residue, number, atom, element, x, y, z)]."""
    all_ = [a for a in atoms(name) if a[1] in ligand[:1] and (a[1] != "OAS" or a[3] not in BACKBONE) or a[1] not in ligand and a[3] not in BACKBONE]
    o = np.mean([a[5] for a in all_ if a[1] == middle[0] and a[3] in middle[1]], axis=0)
    u, _, v = np.linalg.svd(np.array(rows))                                     # the printed rows have three digits; u @ v is the turn next to them
    return [(a[1], a[2], a[3], a[4], *(round(float(q), 3) + 0.0 for q in u @ v @ (a[5] - o))) for a in all_]


def molecule(c, at, bonds, colours=None, width=1.3):
    """A molecule on paper. at: {name: (x, y, letters or "", True when the letters go to the left)}. bonds: [(name, name, order, colour or None, middle of the
    ring or None)], where the last ones may be left out. colours: {name: colour of the letters}."""
    for a, b, *more in bonds:
        order, ink, middle = [*more, *(1, None, None)[len(more):]]
        cut = tuple(CUT if at[k][2] else 0.0 for k in (a, b))
        bond(c, at[a][:2], at[b][:2], order, cut, ink or "ink", width if not ink else (1.7 if order == 1 else 1.1) * width, middle)
    for name, (x, y, word, *left) in at.items():
        if word:
            write(c, (x, y), word, bool(left and left[0]), (colours or {}).get(name, "ink"))


def above(c, p, text, d=0.33, colour="ink"):
    """One letter above (or with a negative d below) an atom, as the H of an NH group in a chain."""
    c.text((p[0], p[1] + d), text, color=colour)


def protein_floor(c, x0, x1, y, h=0.62, words="protein"):
    """A piece of the protein as a floor, with its word."""
    x = np.linspace(x0, x1, 60)
    top = y + h + 0.05 * np.sin(2.6 * (x - x0)) + 0.04 * np.sin(5.3 * (x - x0) + 1)
    c.polygon([(x0, y), (x1, y), *[(a, b) for a, b in zip(x[::-1], top[::-1])]], fill=tint(PROTEIN, 0.62), color=PROTEIN, width=0.9)
    if words:
        c.text(((x0 + x1) / 2, y + h / 2), r"\strut " + words, color=PROTEIN)
