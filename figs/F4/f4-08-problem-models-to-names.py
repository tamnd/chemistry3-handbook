"""F4, Chapter 8, fig:chn-problem-models. Four models with six carbons: which two are one molecule? The still twin of interactive/models-to-names.

Each carbon has a place of the lattice of diamond, so each bond has 1.53 angstroms and each angle 109.5 degrees. Four numbers say in which of the
four directions of the lattice the next carbon lies. The hydrogens are left out.
"""

import numpy as np
from _f4_chain import name_of

from chb.figlib import FULL, figure, models, molecules

WAYS = 1.53 / 3 ** 0.5 * np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])
FOUR = (("a", molecules.structure("structures/3-methylpentane.yaml"), (0, 1, 2, 0, 1), 45, -30),
        ("b", molecules.structure("structures/2-methylpentane.yaml"), (0, 1, 2, 0, 1), 40, -30),
        ("c", molecules.structure("structures/3-methylpentane.yaml"), (2, 1, 0, 3, 2), 5, 10),
        ("d", molecules.structure("structures/2-3-dimethylbutane.yaml"), (0, 1, 2, 0, 3), 5, 5))
assert [name_of(m) for _, m, *_ in FOUR] == ["3-methylpentane", "2-methylpentane", "3-methylpentane", "2,3-dimethylbutane"]


def places(mol, ways):
    """The places of the carbons, with their middle at the origin."""
    at, turn = [np.zeros(3)], [1]
    for n, w in enumerate(ways, 2):
        root = min(mol.neighbours(n)) - 1
        at.append(at[root] + turn[root] * WAYS[w])
        turn.append(-turn[root])
    at = np.array(at) - np.mean(at, axis=0)
    bound = {(min(b.a, b.b), max(b.a, b.b)) for b in mol.bonds}
    for i in range(len(at)):
        for j in range(i + 1, len(at)):
            d = np.linalg.norm(at[i] - at[j])
            assert abs(d - 1.53) < 0.01 if (i, j) in bound else d > 2.49, (mol.name, i + 1, j + 1, d)
    return at


if __name__ == "__main__":
    for name, mol, ways, *_ in FOUR:
        print(name, [[round(float(x), 3) for x in p] for p in places(mol, ways)], [[b.a, b.b, 1] for b in mol.bonds])


@figure("f4-08-problem-models-to-names", size=(FULL, 1.7), panels=4, kind="molecule-3d",
        alt="Four models of balls and sticks, a to d, each with six carbon balls. The hydrogens are left out. a, b and c have three ends, and d has four.")
def problem_models_to_names(*panels):
    for c, (name, mol, ways, turn, tilt) in zip(panels, FOUR, strict=True):
        assert sum(len(mol.neighbours(n)) == 1 for n in range(1, 7)) == (4 if name == "d" else 3)
        models.molecule(c, mol, turn=turn, tilt=tilt, scale=0.55, hydrogens=False, xyz=places(mol, ways))
        c.caption = ""
