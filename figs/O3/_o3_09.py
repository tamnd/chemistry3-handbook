"""Shared by the figures of O3, Chapter 9: valleys and passes, the ratio with a wide, a narrow and a closed door, the game of the
lab, graphs in centimetres, small people, small molecules with two shapes, and the two chairs of N-methylpiperidine.

The halls, the valleys, the passes and the runs are invented and carry the word "model". The numbers of the text are checked here with
an `assert`. Energies are in kJ/mol and temperatures in kelvins.
"""

import math

import numpy as np
from _o3 import GREY, LINES, MODELS, POINT, STRUT, bent, both, computed, cross, hook, measured, model, page, tint, two
from _o3_ideas import INKS

from chb.figlib import physics as pl
from chb.molecule import Atom, Bond, Molecule

A_INK, B_INK, C_INK = MODELS["A"], MODELS["B"], MODELS["C"]
R, T = 8.314462618e-3, 298.15                             # kJ/(mol K), K
RT = R * T
PA, PB, PC = r"$\mathrm{P_A}$", r"$\mathrm{P_B}$", r"$\mathrm{P_C}$"


def ratio(gap, kelvin=T):
    """The ratio for a gap between two tops, in kJ/mol."""
    return math.exp(gap / (R * kelvin))


def shares(heights):
    """The parts of a whole that sit in valleys of these heights, or that go over passes of these heights."""
    w = [math.exp(-h / RT) for h in heights]
    return [x / sum(w) for x in w]


assert [round(ratio(g), 1) for g in (1, 2, 4, 5.7)] == [1.5, 2.2, 5.0, 10.0]
assert [round(ratio(5.7, t), 1) for t in (195.15, 233.15, 273.15, 298.15, 373.15)] == [33.5, 18.9, 12.3, 10.0, 6.3]


# ------------------------------------------------------------------------------- the door: K = 0.1, exits 0.1 and 10 per second
BAL, KA, KB = 0.1, 0.1, 10.0


def at_the_end(door, bal=BAL, ka=KA, kb=KB):
    """The ratio B to A of the products at the end, for a door with this constant from B to A, from a start in balance."""
    return bal * kb / ka * (door * (1 + bal) + ka) / (door * (1 + bal) + kb)


def run(door, times, a=None, bal=BAL, ka=KA, kb=KB):
    """The shares of A, B, P_A and P_B at the times; a is the share of A at the start, or None for the balance."""
    a = 1 / (1 + bal) if a is None else a
    m = np.array([[-ka - bal * door, door], [bal * door, -kb - door]])
    vals, vecs = (part.real for part in np.linalg.eig(m))
    s = np.linalg.solve(vecs, [a, 1 - a])
    out = []
    for t in times:
        now = vecs @ (s * np.exp(vals * t))
        area = vecs @ (s * np.where(np.abs(vals) < 1e-15, t, (np.exp(vals * t) - 1) / vals))
        out.append((now[0], now[1], ka * area[0], kb * area[1]))
    return np.array(out)


def so_far(door, times, **kw):
    r = run(door, times, **kw)
    return r[:, 3] / r[:, 2]


assert [round(at_the_end(d), 2) for d in (0, 1, 10, 100, 1000)] == [0.1, 1.08, 5.29, 9.17, 9.91]
assert [round(x, 2) for x in so_far(1.0, (0.1, 1, 10))] == [6.46, 1.82, 1.11]
assert [round(x, 2) for x in so_far(0.0, (0.1, 1, 10))] == [6.35, 1.05, 0.16]


# ------------------------------------------------------------------------------- the game with twenty counters
def through_b(w, p=1 / 30, q=1 / 6):
    """How many of 20 counters end through B, when the door gives a counter a new room in the part w of the rounds."""
    fa = w * q / (1 - (1 - w * q) * (1 - p))
    fb = (1 - w) + w * (q + (1 - q) * (1 - p) * fa)
    return 20 * (0.85 * fa + 0.15 * fb)


assert [round(through_b(w), 1) for w in (0, 0.01, 0.1, 0.3, 1)] == [3.0, 3.8, 8.6, 13.1, 17.1]


# ------------------------------------------------------------------------------- the page
def say(c, x, y, words, pos="center", **kw):
    """Words with their middle at (x, y), or their left end for pos="right"."""
    c.text((x, y), words if words.startswith("$") else STRUT + words, pos=pos, gap=0, **kw)


def graph(c, box, xr, yr, x, y, xticks, yticks, xl=None, yl=None, grid=True, low=0.78, over=0.25):
    """A frame with the name of the x axis under its middle and the name of the y axis over its top."""
    f = pl.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xticks, yticks=yticks, xticklabels=xl, yticklabels=yl, grid=grid, over=over)
    if x:
        say(c, (box[0] + box[2]) / 2, box[1] - low, x)
    if y:
        say(c, box[0] - 0.1, box[3] + over + 0.25, y, pos="right")
    return f


def smooth(marks, n=30):
    """A soft line through its own valleys and tops."""
    pts = []
    for (x0, y0), (x1, y1) in zip(marks, marks[1:], strict=False):
        for s in np.linspace(0, 1, n, endpoint=False):
            pts.append((x0 + s * (x1 - x0), y0 + (y1 - y0) * (1 - math.cos(math.pi * s)) / 2))
    return pts + [marks[-1]]


def hills(c, box, va, vb, door, pa, pb, low, high, names=("A", "B", PA, PB), width=1.5, down=None, words=True):
    """Two valleys, the door between them and a pass on each side, for heights in kJ/mol. The places along the page: product 0,
    pass 2, valley A 4, door 5.2, valley B 6.4, pass 8.4, product 10.4. Gives the function from (place, height) to the page."""
    f = pl.Frame(c, (0, 10.4), (low, high), box=box)
    down = low + 0.02 * (high - low) if down is None else down
    left = smooth([(0, down), (2, pa), (4, va), (5.2, door)])
    right = smooth([(5.2, door), (6.4, vb), (8.4, pb), (10.4, down)])
    c.path([tuple(f(*p)) for p in left], color=A_INK, width=width)
    c.path([tuple(f(*p)) for p in right], color=B_INK, width=width)
    if words:
        for x, y, t, ink in ((4, va, names[0], A_INK), (6.4, vb, names[1], B_INK)):
            say(c, f(x, 0)[0], f(0, y)[1] - 0.3, t, color=ink)
        for x, t, ink in ((0, names[2], A_INK), (10.4, names[3], B_INK)):
            say(c, f(x, 0)[0], f(0, down)[1] - 0.3, t, color=ink)
    return f


def levels(c, valleys, passes):
    """Three valleys with low hills between them, and beside each valley the way over its own pass, for heights in kJ/mol from one zero."""
    f = pl.Frame(c, (0, 1), (-12, 80), box=(0, 1.0, 1, 6.3))
    y = lambda g: f(0, g)[1]
    mids = (3.6, 6.9, 10.2)
    line = []
    for x, v in zip(mids, valleys, strict=True):
        line += [(x - 1.65, 30), (x, v)]
    line += [(mids[2] + 1.65, 30)]
    pts = smooth(line)
    c.path([(x, y(g)) for x, g in pts], color="ink", width=1.6)
    c.arrow((1.0, 0.9), (1.0, 6.4), color=GREY, width=0.9)
    say(c, 0.85, 6.85, "$G$, kJ/mol, all from one zero", pos="right", color="mutedtext")
    for g in (0, 20, 40, 60, 80):
        c.segment((0.9, y(g)), (1.0, y(g)), color=GREY, width=0.8)
        say(c, 0.8, y(g), str(g), pos="left", size="footnotesize")
    for k, (x, v, p, ink) in enumerate(zip(mids, valleys, passes, (A_INK, B_INK, C_INK), strict=True)):
        c.segment((x - 0.75, y(p)), (x + 0.75, y(p)), color=ink, width=2.4)
        c.arrow((x, y(v) + 0.12), (x, y(p) - 0.08), color=ink, width=1.1, dash="dashed")
        say(c, x + 0.9, y(p), f"pass {p}", pos="right", color=ink)
        say(c, x, y(p) + 0.35, f"to product {k + 1}", color=ink)
        say(c, x, y(v) - 0.32, f"shape {k + 1}: {v}", color=ink)
    model(c, 13.3, 0.25)


def level(c, p, q, colour=GREY, width=0.7):
    c.segment(p, q, color=colour, width=width, dash="dotted")


def person(c, x, y, h=1.0, ink=GREY, fill=0.75):
    """A person with the feet at (x, y): a head and a body, and no face."""
    r, w = 0.17 * h, 0.2 * h
    c.path([(x - w, y), (x - w, y + 0.42 * h), (x - 0.6 * w, y + 0.6 * h), (x + 0.6 * w, y + 0.6 * h), (x + w, y + 0.42 * h), (x + w, y)],
           closed=True, color=ink, width=0.9, fill=tint(ink, fill))
    c.circle((x, y + 0.79 * h), r, fill=tint(ink, fill), color=ink, width=0.9)


def rooms(c, x, y, w, h, wide=True, inks=(A_INK, B_INK), gap=None, exits=0.5):
    """Two rooms beside each other, seen from above, with the lower left corner at (x, y): a door in the wall between them, or none,
    and an exit in each outer wall. Gives the middle of the left room, of the right one and the height of the doors."""
    m, mid = x + w / 2, y + h / 2
    d = 0.5 * exits
    gap = (0.6 * h if wide else 0) if gap is None else gap
    for ink, x0, x1 in ((inks[0], x, m), (inks[1], x + w, m)):
        c.path([(x0, mid + d), (x0, y + h), (x1, y + h)], color=ink, width=1.6)
        c.path([(x0, mid - d), (x0, y), (x1, y)], color=ink, width=1.6)
    if gap:
        for s in (-1, 1):
            c.segment((m, mid + s * h / 2), (m, mid + s * gap / 2), color=GREY, width=1.6)
    else:
        c.segment((m, y), (m, y + h), color=GREY, width=2.4)
    return (x + w / 4, mid), (x + 3 * w / 4, mid), mid


def shape(c, x, y, kind, s=0.3, ink=None, partner=False, turn=0.0):
    """A small molecule of four balls: "A" is stretched, "B" is folded. partner is the square that a reaction has added."""
    ink = ink or MODELS[kind]
    base = ((-1.5, -0.25), (-0.5, 0.25), (0.5, -0.25), (1.5, 0.25)) if kind == "A" else ((-0.75, -0.55), (-0.6, 0.45), (0.4, 0.55), (0.75, -0.35))
    co, si = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    pts = [(x + s * (co * u - si * v), y + s * (si * u + co * v)) for u, v in base]
    c.path(pts, color=ink, width=1.4)
    for k, p in enumerate(pts):
        c.circle(p, 0.36 * s, n=36, fill=ink if k else "white", color=ink, width=0.9)
    if partner:
        u, v = pts[0]
        r = 0.42 * s
        c.path([(u - r, v - r), (u + r, v - r), (u + r, v + r), (u - r, v + r)], closed=True, color=ink, width=0.9, fill=tint(ink, 0.6))
    return pts


def flask(c, x, y, h=2.4, colour="#7CA7C9", level_=0.55):
    """A flask with a clear liquid, with the middle of its floor at (x, y)."""
    w, n = 0.44 * h, 0.13 * h
    top = y + h
    c.path([(x - w * (1 - 0.72 * level_), y + 0.72 * h * level_), (x - w, y), (x + w, y), (x + w * (1 - 0.72 * level_), y + 0.72 * h * level_)],
           closed=True, color=None, fill=tint(colour, 0.72))
    c.path([(x - n, top), (x - n, y + 0.72 * h), (x - w, y), (x + w, y), (x + n, y + 0.72 * h), (x + n, top)], color=GREY, width=1.2)
    c.segment((x - 1.35 * n, top), (x + 1.35 * n, top), color=GREY, width=1.2)


def peaks(places, wide):
    """A spectrum as a function: places is a list of (place, area), with one width."""
    return lambda x: sum(a * wide / ((x - p) ** 2 + wide ** 2) / math.pi for p, a in places)


def noise(seed, n, size):
    return size * np.random.default_rng(seed).normal(size=n)


# ------------------------------------------------------------------------------- the two chairs of the amine
RING, N_C, C_H = 1.50, 1.46, 1.09                         # angstroms, round lengths; all angles are those of a tetrahedron


def chair_amine(upright):
    """N-methylpiperidine as an ideal chair, with the axis of the ring upright and the nitrogen atom at its corner 0. Gives the molecule
    and its places. The place without an atom at the nitrogen is the lone pair."""
    r = math.sqrt(8 / 9)
    atoms, xyz, bonds, tops = [], [], [], []
    for k in range(6):
        a = math.radians(60 * k)
        s = 1 if k % 2 == 0 else -1
        u = np.array([math.cos(a), math.sin(a), 0])
        p = RING * (r * u + (0, 0, s / 6))
        atoms.append("N" if k == 0 else "C")
        xyz.append(p)
        tops.append((p, np.array([0, 0, s]), r * u - (0, 0, s / 3)))
    bonds += [(k, (k + 1) % 6) for k in range(6)]
    for k in range(1, 6):
        for way in tops[k][1:]:
            atoms.append("H")
            xyz.append(tops[k][0] + C_H * way)
            bonds.append((k, len(xyz) - 1))
    way = tops[0][1] if upright else tops[0][2]
    methyl = tops[0][0] + N_C * way
    atoms.append("C")
    xyz.append(methyl)
    me = len(xyz) - 1
    bonds.append((0, me))
    side = np.cross(way, (0, 1, 0)) * (1 if upright else -1)      # on the side away from the lone pair
    side = side / np.linalg.norm(side)
    third = np.cross(way, side)
    for k in range(3):
        a = math.radians(120 * k)                         # staggered: one hydrogen atom stands opposite the lone pair
        w = way / 3 + r * (math.cos(a) * side + math.sin(a) * third)
        atoms.append("H")
        xyz.append(methyl + C_H * w)
        bonds.append((me, len(xyz) - 1))
    lone = tops[0][0] + 0.95 * (tops[0][2] if upright else tops[0][1])
    xyz = np.array(xyz)
    mol = Molecule("", [Atom(s) for s in atoms], [Bond(*b) for b in bonds], record={"space": {"xyz": xyz.tolist()}})
    return mol, xyz, lone


def nearest(upright):
    """The distance in angstroms from the carbon atom of the methyl group to the nearest hydrogen atom of the ring."""
    mol, xyz, _ = chair_amine(upright)
    me = next(i for i, a in enumerate(mol.atoms) if i > 5 and a.symbol == "C")
    return min(np.linalg.norm(xyz[me] - xyz[i]) for i in range(6, 16))


__all__ = ["A_INK", "BAL", "B_INK", "C_INK", "GREY", "INKS", "KA", "KB", "LINES", "MODELS", "PA", "PB", "PC", "POINT", "RT", "R", "STRUT", "T", "at_the_end",
           "bent", "both", "chair_amine", "computed", "cross", "flask", "graph", "hills", "hook", "level", "levels", "math", "measured", "model",
           "nearest", "noise", "np", "page", "peaks", "person", "pl", "ratio", "rooms", "run", "say", "shape", "shares", "smooth", "so_far",
           "through_b", "tint", "two"]
