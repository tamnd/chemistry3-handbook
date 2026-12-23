"""O1, Chapter 3, fig:whe-check-holder. Five pairs of acids, for the check question."""

from _o1_03 import molecules, page, put, words

from chb.figlib import FULL, figure

M = {n: molecules.structure(f) for n, f in (("alcohol", "structures/ethanol.yaml"), ("thiol", "structures/ethanethiol.yaml"),
     ("fluorine", "structures/2-2-2-trifluoroethanol.yaml"), ("side", "structures/2-phenylethanol.yaml"), ("ring", "structures/4-methylphenol.yaml"),
     ("ethene", "structures/ethene.yaml"), ("ethyne", "structures/ethyne.yaml"), ("amine", "structures/methylamine.yaml"), ("methanol", "structures/methanol.yaml"))}
PAIRS = [("A", "alcohol", "thiol", False), ("B", "fluorine", "alcohol", False), ("C", "side", "ring", False), ("D", "ethyne", "ethene", True),
         ("E", "amine", "methanol", True)]


def straight(c, p):
    """Ethyne with its four atoms on one line."""
    full = M["ethyne"].with_hydrogens()
    full.xy = [(0, 0), (1, 0), (-1, 0), (2, 0)]
    return molecules.skeletal(c, full, p, bond=molecules.LEWIS, letters="all")


@figure("o1-03-check-which-holder", size=(FULL, 3.15), kind="structure",
        alt="Five pairs of structures. A: ethanol and ethanethiol. B: 2,2,2-trifluoroethanol and ethanol. C: 2-phenylethanol, with the group OH on a chain, and "
            "4-methylphenol, with the group OH on the ring. D: ethyne and ethene. E: methylamine and methanol.")
def pairs(c):
    page(c, FULL, 3.15)
    for (letter, a, b, full), (x, y, gap) in zip(PAIRS, ((0.3, 6.9, 2.9), (6.8, 6.9, 3.1), (0.3, 4.2, 4.6), (0.3, 1.25, 3.3), (6.8, 1.25, 2.9)), strict=True):
        words(c, x, y + 0.75, letter, "mutedtext")
        for name, xx in ((a, x + 0.55), (b, x + 0.55 + gap)):
            mol = M[name]
            put(c, straight if name == "ethyne" else (lambda cc, p, mol=mol: molecules.lewis(cc, mol, p)) if full else (lambda cc, p, mol=mol: molecules.skeletal(cc, mol, p, bond=0.85)), xx, y)
