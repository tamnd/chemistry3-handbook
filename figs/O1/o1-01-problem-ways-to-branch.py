"""O1, Chapter 1, fig:car-nine-alcohols. Nine drawings of the eight alcohols C5H12O. Two of them are the same molecule. The figure does not tell which."""

from _o1_01 import page, shape, skeleton, written

from chb.figlib import FULL, figure

DRAWN = (("CCCCCO", None, False), ("CC(C)C(C)O", [1, 2, 4, 5], False), ("CCC(O)CC", [1, 2, 3, 5, 6], True),
         ("CCC(C)CO", [1, 2, 3, 5, 6], False), ("CCC(C)(C)O", [1, 2, 3, 4], True), ("CCCC(C)O", [1, 2, 3, 4, 5], False),
         ("CC(O)C(C)C", [1, 2, 4, 5], True), ("CC(C)(C)CO", [1, 2, 5, 6], False), ("CC(C)CCO", [1, 2, 4, 5, 6], True))


def word(mol):
    """The skeleton with the oxygen marked by three extra ends, so that no branch of carbons can look like it."""
    n, o = len(mol.atoms), next(i for i, a in enumerate(mol.atoms) if a.symbol == "O")
    return shape(n + 3, [*((b.a, b.b) for b in mol.bonds), *((o, n + k) for k in range(3))])


MOLS = [written(*d) for d in DRAWN]
WORDS = [word(m) for m in MOLS]
assert {m.formula for m in MOLS} == {"C5H12O"} and len(set(WORDS)) == 8 and WORDS[1] == WORDS[6]


@figure("o1-01-problem-ways-to-branch", size=(FULL, 2.7), aspect="auto", kind="structure",
        alt="Nine skeletons with the letters a to i, each with five carbon atoms and one OH group: pentan-1-ol, 3-methylbutan-2-ol, pentan-3-ol, 2-methylbutan-1-ol, 2-methylbutan-2-ol, "
            "pentan-2-ol, another drawing with four carbons in the chain and one branch, 2,2-dimethylpropan-1-ol and 3-methylbutan-1-ol.")
def ways(c):
    page(c, FULL, 2.7)
    for k, mol in enumerate(MOLS):
        x, y = 2.35 + 4.45 * (k % 3), 5.75 - 2.27 * (k // 3)
        c.text((x - 1.95, y + 0.55), rf"\strut\textbf{{{'abcdefghi'[k]}}}", color="mutedtext")
        skeleton(c, mol, (x + 0.1, y), 0.66)
