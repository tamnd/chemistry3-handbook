"""F4, Chapter 8, fig:chn-builders. Three clay models with eight balls and seven sticks each: three molecules with one formula."""

from itertools import combinations

import numpy as np
from _f4_chain import best_chain, name_of, page

from chb.figlib import FULL, figure, molecules
from chb.figlib import models

COLOURS = "real"
CLAY = (("Ana", molecules.structure("structures/octane.yaml"), "#C2410C", 2.4, 0.42),
        ("Bao", molecules.structure("structures/3-ethyl-2-methylpentane.yaml"), "#1D6FA5", 7.0, 0.58),
        ("Chidi", molecules.structure("structures/2-2-4-trimethylpentane.yaml"), "#3F7D3A", 11.2, 0.58))
assert len({name_of(m) for _, m, *_ in CLAY}) == 3 and {m.formula for _, m, *_ in CLAY} == {"C8H18"}
assert [len(best_chain(m)) for _, m, *_ in CLAY] == [8, 5, 5]


def open_view(xyz):
    """The view in which no ball hides behind another one: the smallest distance on the page is as large as it can be."""
    def least(way):
        q = models.view(xyz, *way)[:, :2]
        return min(np.hypot(*(a - b)) for a, b in combinations(q, 2))

    return max(((turn, tilt) for turn in range(0, 180, 10) for tilt in range(0, 91, 10)), key=least)


def clay(c, mol, p, colour, s):
    xyz = np.asarray(models.mo.solid(mol)[1], float)[: len(mol.atoms)]
    q = models.view(xyz, *open_view(xyz))
    mid = (q[:, :2].min(axis=0) + q[:, :2].max(axis=0)) / 2
    at = np.asarray(p) + s * (q[:, :2] - mid)
    r = 0.4 * s
    for b in mol.bonds:
        c.segment(at[b.a], at[b.b], color="#A16207", width=2.2)
    for i in np.argsort(q[:, 2]):
        c.circle(at[i], r, n=40, fill=colour, color="#1E293B", width=0.7)
        c.circle((at[i][0] - 0.3 * r, at[i][1] + 0.35 * r), 0.16 * r, n=16, fill="#FFFFFF", color=None)


@figure("f4-08-three-builders", size=(FULL, 1.75), aspect="auto", kind="molecule-3d",
        alt="Three models of clay balls and toothpicks, each with eight balls and seven sticks. The first is one chain of "
            "eight. The second has a chain of five with two branches. The third has a chain of five with three branches.")
def three_builders(c):
    page(c, FULL, 1.75)
    for who, mol, colour, x, s in CLAY:
        clay(c, mol, (x, 2.5), colour, s)
        c.text((x, 0.35), rf"\strut {who}", color="mutedtext")
