"""F4, Chapter 10, fig:rin-problem-find. Three medicines with rings of this chapter."""

from _f4_ring import MARK, page, skeleton, straight, turned
from chb.figlib import FULL, figure, molecules

PARACETAMOL = molecules.structure("structures/paracetamol.yaml")
NAPROXEN = molecules.structure("structures/naproxen.yaml")
OMEPRAZOLE = molecules.structure("structures/omeprazole.yaml")
assert [sorted(len(r) for r in m.rings()) for m in (PARACETAMOL, NAPROXEN, OMEPRAZOLE)] == [[6], [6, 6], [5, 6, 6]]
assert [sum(a.symbol == "N" for a in m.atoms) for m in (PARACETAMOL, NAPROXEN, OMEPRAZOLE)] == [1, 0, 3]


def flat(mol):
    """The drawing turned so that its longest way lies along the page."""
    n = len(mol.atoms)
    a, b = max(((i, j) for i in range(n) for j in range(i)), key=lambda p: sum((s - t) ** 2 for s, t in zip(mol.xy[p[0]], mol.xy[p[1]], strict=True)))
    return min((straight(mol, a + 1, b + 1, 6 * k) for k in range(-3, 4)), key=lambda m: max(y for _, y in m.xy) - min(y for _, y in m.xy))


@figure("f4-10-problem-find-the-ring", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Three skeletons. Paracetamol: a benzene ring with OH at one end and NH, CO, CH3 at the other. Naproxen: two benzene rings with a shared "
            "side, OCH3 at one end and a carbon with a methyl group and COOH at the other. Omeprazole: a benzene ring that shares a side with a ring "
            "of five with NH and N, then S double bond O and CH2, then a ring of six with N.")
def problem_find_the_ring(c):
    page(c, FULL, 2.0)
    for mol, name, x in ((turned(flat(PARACETAMOL), 60), "paracetamol", 1.45), (flat(NAPROXEN), "naproxen", 5.2), (flat(OMEPRAZOLE), "omeprazole", 10.5)):
        skeleton(c, mol, (x, 2.9), 0.57)
        c.text((x, 0.4), rf"\strut \textbf{{{name}}}", color=MARK)
