"""F4, Chapter 3, fig:sal-gypsum. Layers of water in gypsum, from COD entry 9013164 (room pressure): a = 6.277, b = 15.181,
c = 5.672 angstrom, beta = 114.11 degrees, space group C 2/c. The view is along the edge c, with b upwards."""

import itertools
import math

import numpy as np
from _f4_tags import MARK, page

from chb.figlib import FULL, figure
from chb.figlib import elements as el

A, B, C, BETA = 6.277, 15.181, 5.672, math.radians(114.11)
SITES = (("Ca", (0, 0.1705, 0.25)), ("S", (0, 0.32727, 0.75)), ("O", (0.08319, 0.27218, 0.59103)),
         ("O", (0.19997, 0.38195, 0.91298)), ("Ow", (-0.20823, 0.06826, -0.07831)), ("H", (-0.258, 0.087, -0.234)),
         ("H", (-0.244, 0.020, -0.077)))
OPS = (lambda x, y, z: (x, y, z), lambda x, y, z: (x, -y, z + 0.5), lambda x, y, z: (-x, y, 0.5 - z),
       lambda x, y, z: (-x, -y, -z))
R = {"Ca": 0.62, "S": 0.5, "O": 0.36, "Ow": 0.42, "H": 0.24}


def space(p):
    x, y, z = p
    return np.array([A * x * math.sin(BETA), B * y, C * z + A * x * math.cos(BETA)])


def atoms(xs, ys, zs):
    """All atoms whose places are in the box of fractions, each once, as {rounded fractions: kind}."""
    out = {}
    for (kind, p), op, (u, v), n in itertools.product(SITES, OPS, ((0, 0), (0.5, 0.5)),
                                                      itertools.product(range(-3, 4), repeat=3)):
        q = tuple(round(float(t), 5) for t in np.add(np.add(op(*p), (u, v, 0)), n))
        if all(a <= t < b for t, (a, b) in zip(q, (xs, ys, zs), strict=True)):
            out[q] = kind
    return out


CELL = atoms((0, 1), (0, 1), (0, 1))
KINDS = list(CELL.values())
assert [KINDS.count(k) for k in ("Ca", "S", "O", "Ow", "H")] == [4, 4, 16, 8, 16]      # CaSO4 and two waters, four times
WIDEBOX = atoms((-1, 4.5), (-0.8, 1.8), (-1, 2))


def near(p, kinds, reach):
    return [q for q, k in WIDEBOX.items() if k in kinds and 0.01 < np.linalg.norm(space(q) - space(p)) < reach]


CALCIUM = next(p for p, k in CELL.items() if k == "Ca" and 0.2 < p[1] < 0.8)
assert (len(near(CALCIUM, ("O",), 2.7)), len(near(CALCIUM, ("Ow",), 2.7))) == (6, 2)


@figure("f4-03-water-in-gypsum", size=(FULL, 2.1), aspect="auto", kind="crystal",
        alt="A side view of the crystal of gypsum. Two layers of calcium ions and sulfate ions lie across the picture. "
            "Between them lies a layer of water molecules, each drawn as one oxygen with two hydrogens. The molecules of "
            "water have places as regular as those of the ions.")
def water_in_gypsum(c):
    page(c, FULL, 2.1)
    scale, x0, low = 0.5, 0.95, 0.12
    whole = []                                    # ions and molecules that lie in the slab with their middle
    for p, k in WIDEBOX.items():
        if not (0 <= p[0] < 3.4 and low <= p[1] <= 0.72 and 0 <= p[2] < 0.5):
            continue
        if k == "Ca":
            whole.append((p, "Ca", []))
        elif k == "S":
            whole.append((p, "S", near(p, ("O",), 1.6)))
            assert len(whole[-1][2]) == 4
        elif k == "Ow":
            whole.append((p, "Ow", near(p, ("H",), 1.2)))
            assert len(whole[-1][2]) == 2

    def at(p):
        q = space(p)
        return np.array([x0 + scale * q[0], 0.45 + scale * (q[1] - B * low)]), q[2]

    parts = []
    for p, k, others in whole:
        a, d = at(p)
        parts.append((d, k, a))
        for q in others:
            b, e = at(q)
            parts.append((e, "O" if k == "S" else "H", b))
            parts.append((min(d, e) - 0.01, "", (a, b)))
    for _, k, a in sorted(parts, key=lambda t: t[0]):
        if not k:
            c.segment(*a, color="muted", width=2.2)
            continue
        el.atom(c, a, "O" if k == "Ow" else k, r=scale * R[k], show="none" if k == "H" else "symbol", charge=2 if k == "Ca" else 0)
    for y, colour, words in ((0.1705, "ink", "ions"), (0.43174, MARK, "water"), (0.6705, "ink", "ions")):
        h = 0.45 + scale * B * (y - low)
        c.text((11.7, h), r"\strut " + words, pos="right", gap=0, color=colour)
