"""F7, Tables, fig:f7-axes-of-the-groups. How the fifteen groups stand: one body for each, with x, y and z."""

import math

import numpy as np
from _f7 import STRUT, _spot, group, page
from _f7_02 import made
from _f7_99 import STANDS, same
from _f7_groups import GROUP

from chb.figlib import FULL, figure, models, tint

assert same()                                                                   # the page on the disk is the one of the program
TURN_, TILT = -28, 17
BLADE, EDGE = "#7FA7D6", "#334155"


def orbit(g, p):
    """All places that the moves of the group make from one place."""
    out = []
    for m in GROUP[g]:
        q = np.asarray(m, float) @ np.asarray(p, float)
        if not any(np.linalg.norm(q - o) < 1e-6 for o in out):
            out.append(q)
    return out


def flat(d, a):
    return (d * math.cos(math.radians(a)), d * math.sin(math.radians(a)), 0.0)


# group: the atoms by their kind and one place of each kind, how many come out, and the longest bond
A = 1.09 / math.sqrt(3)
BODIES = {
    "C2v": ([("O", (0, 0, 0.35)), ("H", (0, 0.95, -0.4))], 3, 1.3),
    "C2h": ([("C", (0.66, 0, 0)), ("Cl", (1.53, 1.5, 0)), ("H", (1.2, -0.95, 0))], 6, 1.8),
    "D2h": ([("C", (0, 0, 0.67)), ("H", (0, 0.93, 1.24))], 6, 1.4),
    "C3v": ([("N", (0, 0, 0.3)), ("H", (0.95, 0, -0.1))], 4, 1.1),
    "D3h": ([("B", (0, 0, 0)), ("F", flat(1.31, 0))], 4, 1.4),
    "D3d": ([("C", (0, 0, 0.77)), ("H", (0, 1.02, 1.16))], 8, 1.6),
    "C4v": ([("Br", (0, 0, -0.1)), ("F", (1.76, 0, 0)), ("F", (0, 0, 1.6))], 6, 1.8),
    "D2d": ([("C", (0, 0, 0)), ("C", (0, 0, 1.31)), ("H", (0.66, 0.66, 1.87))], 7, 1.4),
    "D4h": ([("Xe", (0, 0, 0)), ("F", (1.95, 0, 0))], 5, 2.0),
    "D6h": ([("C", flat(1.39, 0)), ("H", flat(2.47, 0))], 12, 1.4),
    "Td": ([("C", (0, 0, 0)), ("H", (A, A, A))], 5, 1.1),
    "Oh": ([("S", (0, 0, 0)), ("F", (1.56, 0, 0))], 7, 1.6),
}
SIZE = {"C2v": 0.62, "C2h": 0.42, "D2h": 0.5, "C3v": 0.66, "D3h": 0.52, "D3d": 0.5, "C4v": 0.42, "D2d": 0.42, "D4h": 0.41, "D6h": 0.34, "Td": 0.68, "Oh": 0.47}
MADE_UP = {"D3", "D6", "O"}                                                     # drawn bodies, no molecules
assert set(BODIES) | MADE_UP == {g for g, *_ in STANDS}


def seen(p):
    """From the axes of the group to those of the drawing, where y is up: z goes up, y to the right and x toward the reader."""
    return np.array([p[1], p[2], p[0]], float)


def body(g):
    atoms = [(s, seen(q)) for s, p in BODIES[g][0] for q in orbit(g, p)]
    assert len(atoms) == BODIES[g][1], (g, len(atoms))
    bonds = [(i, j) for i in range(len(atoms)) for j in range(i) if np.linalg.norm(atoms[i][1] - atoms[j][1]) < BODIES[g][2] + 0.05
             and not (atoms[i][0] == atoms[j][0] == "H") and {atoms[i][0], atoms[j][0]} != {"F"}]
    return made([s for s, _ in atoms], [p for _, p in atoms], bonds)


def cross(c, v, reach, atoms=(), cube=0.0):
    """The three axes as parts with a depth. No line runs over the letter of an atom, and outside a cube only the three ends on our side show."""
    out = []
    for way, long in zip(((1, 0, 0), (0, 1, 0), (0, 0, 1)), reach, strict=True):
        for k in range(32):
            a, b = (seen(way) * long * (2 * j / 32 - 1) for j in (k, k + 1))
            mid = (a + b) / 2
            if any(np.linalg.norm(mid - p) < 0.36 for p in atoms) or (cube and mid.sum() < cube):
                continue
            (p, z), (q, w) = _spot(a, *v), _spot(b, *v)
            out.append(((z + w) / 2 + (9 if cube else 0), lambda p=p, q=q: c.segment(p, q, color="#94A3B8", width=0.9)))
    return out


def sheets(g):
    """The parts of the bodies that are no molecule: blades of a propeller, or a cube with a small wheel on each face."""
    if g in ("D3", "D6"):
        n = int(g[1])
        lean = math.radians(30)
        side = np.array([0, math.cos(lean), math.sin(lean)])
        wide = 0.55 if n == 3 else 0.32
        one = [np.array([0.12, 0, 0]) + 0.06 * side, np.array([1.25, 0, 0]) + wide * side, np.array([1.25, 0, 0]) - wide * side, np.array([0.12, 0, 0]) - 0.06 * side]
        fill = (BLADE, BLADE)
        parts = [(one, fill)]
    else:
        face = [np.array(p, float) for p in ((0.8, 0.8, 0.8), (0.8, -0.8, 0.8), (0.8, -0.8, -0.8), (0.8, 0.8, -0.8))]
        hook = [np.array(p, float) for p in ((0.801, 0.08, 0.0), (0.801, 0.6, 0.0), (0.801, 0.45, 0.38))]
        parts = [(face, ("white", "white")), (hook, (BLADE, BLADE))]
    out = []
    for shape, fill in parts:
        found = []
        for m in GROUP[g]:
            new = [np.asarray(m, float) @ p for p in shape]
            if not any(all(min(np.linalg.norm(p - q) for q in old) < 1e-6 for p in new) for old in found):
                found.append(new)
        out += [(f, fill) for f in found]
    return out


def own(c, g, v, reach):
    pieces = []
    for shape, (fill, _) in sheets(g):
        spots = [_spot(seen(p), *v) for p in shape]
        depth = sum(z for _, z in spots) / len(spots)
        if g == "O":
            normal = sum(shape) / len(shape)
            axis = np.eye(3)[int(np.argmax(np.abs(normal)))] * np.sign(normal[int(np.argmax(np.abs(normal)))])
            if _spot(seen(axis), *v)[1] <= 0:
                continue
            depth = 2.0 + (fill != "white")
        pieces.append((depth, lambda s=[p for p, _ in spots], fill=fill: c.path(s, closed=True, color=EDGE, width=0.9, fill=fill)))
    for _, draw in sorted(pieces + cross(c, v, reach, cube=0.8 if g == "O" else 0.0), key=lambda t: t[0]):
        draw()


@figure("f7-99-axes-of-the-groups", size=(FULL, 3.6), kind="molecule-3d",
        alt="Fifteen small pictures, each with three thin axes: z up, y to the right and x toward the reader. "
            + " ".join(f"{g}, {len(GROUP[g])} moves: {name or 'a wheel of six leaning blades'}." for g, _, name, _ in STANDS))
def fifteen(c):
    page(c, FULL, 3.6)
    for k, (g, *_) in enumerate(STANDS):
        x, y = 1.35 + 2.69 * (k % 5), 7.5 - 3.02 * (k // 5)
        c.rounded_rect(x - 1.29, y - 1.38, x + 1.29, y + 1.55, 0.1, color=tint("muted", 0.6), fill="white", width=0.6)
        size = SIZE.get(g, 0.62)
        v = (TURN_, 36 if g in ("D3", "D6") else TILT, size, (x, y - 0.12))
        half = 1.05 / size
        reach = (2.5 if g == "O" else 1.3 * half, half, half)
        if g in MADE_UP:
            own(c, g, v, reach)
        else:
            mol, xyz = body(g)
            models.molecule(c, mol, TURN_, TILT, scale=size, at=v[3], xyz=xyz, more=cross(c, v, reach, atoms=xyz))
        for way, name, long in zip(((1, 0, 0), (0, 1, 0), (0, 0, 1)), "xyz", reach, strict=True):
            p, _ = _spot(seen(way) * (long + (0.3 if name == "x" else 0.14) / size), *v)
            c.label(p, name, pos="center", size="footnotesize", color="muted", gap=0)
        c.label((x - 1.2, y + 1.32), group(g), pos="right", gap=0)
        c.text((x + 1.2, y + 1.32), STRUT + str(len(GROUP[g])), pos="left", color="muted", gap=0)
