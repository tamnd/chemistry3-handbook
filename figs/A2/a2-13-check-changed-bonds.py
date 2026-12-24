"""A2, Chapter 13, fig:wrg-check-bonds. Two cages with the formula C6H10."""

from _a2_13 import FULL, STRUT, figure, molecules, np, page


@figure("a2-13-check-changed-bonds", size=(FULL, 1.5), aspect="auto", kind="structure",
        alt="Two skeletal formulas without numbers. Left, bicyclo[2.2.0]hexane: two squares that share one side. Right, "
            "bicyclo[2.1.1]hexane: a square whose opposite corners are joined by a bridge of two carbon atoms.")
def check_changed_bonds(c):
    page(c, FULL, 1.5)
    for name, x, words in (("bicyclo-2-2-0-hexane", 3.6, "bicyclo[2.2.0]hexane"), ("bicyclo-2-1-1-hexane", 9.9, "bicyclo[2.1.1]hexane")):
        mol = molecules.structure(f"structures/{name}.yaml")
        xy = np.asarray(mol.xy, float)
        mid = (xy.min(axis=0) + xy.max(axis=0)) / 2
        molecules.skeletal(c, mol, at=tuple(np.array([x, 2.25]) + 1.25 * (xy[0] - mid)), bond=1.25)
        c.text((x, 0.35), STRUT + words)
