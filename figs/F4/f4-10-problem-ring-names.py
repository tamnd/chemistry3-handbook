"""F4, Chapter 10, fig:rin-problem-names. Eight rings to name, numbered and without their names."""

from _f4_ring import MARK, molecule, page, turned
from chb.figlib import FULL, figure, molecules

EIGHT = (("1-bromo-3-chlorobenzene", 0), ("2-methylphenol", 60), ("4-ethylbenzoic-acid", 0), ("2-chloro-1-4-dimethylbenzene", 90),
         ("3-methylcyclohexan-1-ol", 0), ("3-methoxyaniline", 0), ("3-chloropyridine", 120), ("2-methylfuran", 90))
MOLS = [(molecules.structure(f"structures/{name}.yaml"), deg) for name, deg in EIGHT]
assert [len(m.rings()[0]) for m, _ in MOLS] == [6] * 7 + [5]
assert [sum(b.order == 2 for b in m.bonds) == 0 for m, _ in MOLS] == [k == 4 for k in range(8)]


@figure("f4-10-problem-ring-names", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Eight numbered skeletons. 1: a benzene ring with Br and Cl. 2: benzene with OH and a methyl group. 3: benzene with COOH and an ethyl "
            "group. 4: benzene with Cl and two methyl groups. 5: a ring of six without double lines, with OH and methyl. 6: benzene with NH2 and "
            "OCH3. 7: a ring of six with one N, and Cl. 8: a ring of five with O, and methyl.")
def problem_ring_names(c):
    page(c, FULL, 2.5)
    for k, (mol, deg) in enumerate(MOLS):
        x, y = 1.85 + 3.3 * (k % 4), 4.85 - 3.1 * (k // 4)
        molecule(c, turned(mol, deg), (x, y), bond=0.68)
        c.label((x - 1.45, y + 1.05), rf"\mathbf{{{k + 1}}}", pos="center", color=MARK)
