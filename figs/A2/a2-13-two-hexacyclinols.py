"""A2, Chapter 13, fig:wrg-two-structures. The structure of 2002 and the one of today, with the oxygen atoms in colour that stand elsewhere."""

from _a2_13 import A, B, FULL, GREY, STRUT, figure, molecules, np, page


@figure("a2-13-two-hexacyclinols", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="Two skeletal formulas with the formula C23H28O7. The left one has a bridge of two oxygen atoms in colour. In the "
            "right one, one of the two makes a ring of three with two carbon atoms and the other stands between two carbon atoms.")
def two_hexacyclinols(c):
    page(c, FULL, 3.1)
    for name, x, lit, word, ink in (("hexacyclinol-proposed-2002", 3.3, (24, 25), "2002", B), ("hexacyclinol", 10.1, (19, 29), "today", A)):
        mol = molecules.structure(f"structures/{name}.yaml")
        xy = np.asarray(mol.xy, float)
        mid = (xy.min(axis=0) + xy.max(axis=0)) / 2
        molecules.skeletal(c, mol, at=tuple(np.array([x, 4.2]) + 0.72 * (xy[0] - mid)), bond=0.72, highlight=lit)
        c.text((x, 0.4), STRUT + word, color=ink)
    c.segment((6.73, 0.4), (6.73, 7.4), color=GREY, width=0.6, dash="dotted")
