"""O1, Chapter 6, fig:mir-three-views. Sugar water in three views: a clear glass, a crowd of molecules that lie in all directions,
and the skeleton of sucrose with its nine centres."""

import numpy as np
from _o1_06 import CENTRE, OUT, WATER, grey, mid, polar, rows, star, tint

from chb.figlib import FULL, figure, molecules, physics, style
from chb.figlib import chem as ch

COLOURS = "real"
W, H = 4.36, 5.3


def centres(mol):
    """The atoms with a hand in the record."""
    return [i + 1 for i, a in enumerate(mol.atoms) if a.stereo]


def small(c, x, y, turn, s=0.33):
    """A molecule of sucrose from far away: a ring of six, a ring of five and an oxygen atom between them."""
    u = polar(turn)
    for d, n, r, col in ((-0.62, 6, 0.44, CENTRE), (0.62, 5, 0.38, OUT)):
        o = np.array([x, y]) + s * d * u
        c.path([tuple(o + polar(turn + 180 * (d < 0) + 180 + 360 * k / n, s * r)) for k in range(n)], closed=True, fill=tint(col, 0.7), color=col, width=1.0)
    c.circle((x, y + 0.0), 0.05, n=20, fill="#D9534F", color=None)


@figure("o1-06-three-views-sugar-light", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of sugar water. What you see: a clear glass, lighter than the black field around it. What the particles do: many "
            "molecules, each of a larger and a smaller ring, lie in all directions. What the symbols say: the skeleton of sucrose with a "
            "ring round each of its nine centres.")
def three_views(see, do, symbols):
    h = 4.6
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, h)
        c.path([(0, 0), (W, 0), (W, h), (0, h)], color="light", width=style.AXIS, closed=True, layer=0)
    see.path([(0.25, 1.0), (4.11, 1.0), (4.11, 4.35), (0.25, 4.35)], closed=True, fill="#101418", color=None)
    see.path([(1.35, 1.2), (3.01, 1.2), (3.13, 3.4), (1.23, 3.4)], closed=True, fill="#4FA35A", color="#C9D2DC", width=1.8)
    see.path([(1.23, 3.4), (1.2, 3.95)], color="#C9D2DC", width=1.8)
    see.path([(3.13, 3.4), (3.16, 3.95)], color="#C9D2DC", width=1.8)
    physics.ellipse(see, (2.18, 3.4), 0.95, 0.08, fill="#7DBE86", color="#C9D2DC", width=1.0)
    grey(see, W / 2, 0.45, "light where it was black")
    do.path([(0.25, 1.0), (4.11, 1.0), (4.11, 4.35), (0.25, 4.35)], closed=True, fill=tint(WATER, 0.3), color=None)
    rng = np.random.default_rng(6)
    turns = rng.permutation(np.arange(12) * 30 + 7)
    for k in range(12):
        small(do, 0.88 + 1.3 * (k % 3), 1.45 + 0.82 * (k // 3), turns[k])
    grey(do, W / 2, 0.45, "all of the same hand")
    mol = molecules.structure("structures/sucrose.yaml")
    nine = centres(mol)
    assert len(nine) == 9 and len(rows(mol)[0].atoms) == 45
    d = mid(symbols, mol, W / 2, 2.7, 0.43)
    for n in nine:
        star(symbols, d.atom(n), 0.1)
    grey(symbols, W / 2, 0.45, "nine centres")
    for c in (see, do, symbols):
        c.fixed = 0
