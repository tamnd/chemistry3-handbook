"""O3, Chapter 4, fig:sup-spread. Where the minus sits in three anions, from a small Hueckel count.

The count for phenoxide has the oxygen atom at alpha + beta and the bond C-O with beta, like the bonds of the ring. In the anion of
cyclopentadiene the five atoms are equal, so no count is needed. In methoxide the whole minus is on the oxygen atom.
"""

from _o3_04 import RICH, UNDER, molecules, np, page, pka, put, tint, words

from chb.figlib import FULL, figure

H = 2.5
RED = "#BE123C"


def shares(mol):
    """The minus on each atom: the electrons of the four or three filled levels, less one for each atom."""
    n = len(mol.atoms)
    h = np.zeros((n, n))
    for b in mol.bonds:
        h[b.a, b.b] = h[b.b, b.a] = 1
    for i, a in enumerate(mol.atoms):
        h[i, i] = 1.0 if a.symbol == "O" else 0.0
    if n == 2:
        return np.array([1.0 if a.symbol == "O" else 0.0 for a in mol.atoms])
    _, v = np.linalg.eigh(h)
    full = v[:, ::-1][:, :(n + 1) // 2]
    return 2 * (full ** 2).sum(axis=1) - 1


@figure("o3-04-spread-anion-loses-less", size=(FULL, H), kind="structure",
        alt="Three anions with red fields behind the atoms that carry the minus. Methoxide: one strong field on the oxygen atom, loss 13.5 units. Phenoxide: a field on the "
            "oxygen atom and weaker ones on three atoms of the ring, loss 8.0. The anion of cyclopentadiene: five equal weak fields, loss 3.0.")
def spread(c):
    page(c, FULL, H)
    for x, y, record, name, acid, kw in ((1.55, 3.95, "methoxide", "methoxide", "methanol", {"letters": "all"}), (5.45, 3.95, "phenoxide", "phenoxide", "phenol", {}),
                                         (10.8, 3.95, "cyclopentadienide", "cyclopentadienide", "cyclopentadiene", {})):
        mol = molecules.structure(f"structures/{record}.yaml")
        d = put(c, lambda cc, p, mol=mol, kw=kw: molecules.skeletal(cc, mol, p, bond=1.0, **kw), x, y)
        for p, q in zip(d.at, shares(mol), strict=True):
            if q > 0.02:
                c.circle(p, 0.43, fill=tint(RED, 1 - 0.75 * q), color=None, layer=UNDER)
        middle = (min(p[0] for p in d.at) + max(p[0] for p in d.at)) / 2
        words(c, middle, 1.5, name)
        words(c, middle, 0.95, f"from {pka(acid):.1f} to {pka(acid, 'dmso'):.1f}", "mutedtext")
        words(c, middle, 0.4, f"loss: {pka(acid, 'dmso') - pka(acid):.1f} units", RICH)
