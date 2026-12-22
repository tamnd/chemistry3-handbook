"""F4, Chapter 10, fig:rin-problem-same. Nine drawings of five molecules C7H7ClO, turned and flipped."""

from _f4_ring import MARK, molecule, page, upright
from chb.figlib import FULL, figure, molecules

A = molecules.structure("structures/4-chloro-3-methylphenol.yaml")
B = molecules.structure("structures/4-chloro-2-methylphenol.yaml")
C = molecules.structure("structures/2-chloro-5-methylphenol.yaml")
E = molecules.structure("structures/3-chloro-4-methylphenol.yaml")
G = molecules.structure("structures/2-chloro-4-methylphenol.yaml")
# the molecule, the direction of its OH on the page, and a flip
NINE = (("A", A, 90, False), ("B", B, 30, False), ("C", C, -90, False), ("D", A, -90, True), ("E", E, 30, False), ("F", B, 150, True),
        ("G", G, -90, False), ("H", A, 150, False), ("I", C, 90, True))
assert len({m.smiles for _, m, _, _ in NINE}) == 5 and {m.formula for _, m, _, _ in NINE} == {A.formula}


def hydroxyl(mol):
    """The oxygen and its carbon of the ring, with numbers from 1."""
    o = next(k for k, a in enumerate(mol.atoms) if a.symbol == "O")
    return o + 1, mol._near(o)[0] + 1


@figure("f4-10-problem-same-ring", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Nine benzene rings with the letters A to I. Each has a chlorine atom, a methyl group and an OH, and the OH points in another direction "
            "from ring to ring.")
def problem_same_ring(c):
    page(c, FULL, 2.6)
    for k, (letter, mol, deg, flip) in enumerate(NINE):
        row = 0 if k < 5 else 1
        x, y = (1.45 + 2.65 * k, 5.0) if row == 0 else (1.45 + 1.325 + 2.65 * (k - 5), 1.75)
        molecule(c, upright(mol, *hydroxyl(mol), deg, flip), (x, y), bond=0.62, around=[n + 1 for n in mol.rings()[0]])
        c.label((x, y), rf"\mathbf{{{letter}}}", pos="center", color=MARK)
