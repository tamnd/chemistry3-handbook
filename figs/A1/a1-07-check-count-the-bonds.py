"""A1, Chapter 7, fig:edt-check-bonds. EDTA with all its protons, and three other molecules with nitrogens and oxygens."""

from _a1_07 import STRUT, page

from chb.figlib import FULL, figure, molecules

ROWS = (("edta", "EDTA", 2.75, 3.3, 0.35), ("nitrilotriacetic-acid", "nitrilotriacetic acid", 7.85, 3.3, 0.35), ("glycine", "glycine", 11.75, 4.6, 3.35),
        ("ethane-1-2-diamine", "ethane-1,2-diamine", 11.75, 1.55, 0.35))


@figure("a1-07-check-count-the-bonds", size=(FULL, 2.25), aspect="auto", kind="structure",
        alt="Four skeletal formulas. EDTA, C10H16N2O8, has two nitrogens and four acid groups. Nitrilotriacetic acid, C6H9NO6, has one nitrogen and three acid groups. "
            "Glycine has one nitrogen and one acid group, and ethane-1,2-diamine has two nitrogens.")
def bonds(c):
    page(c, FULL, 2.25)
    for f, name, x, y, low in ROWS:
        mol = molecules.structure(f"structures/{f}.yaml")
        xs, ys = [p[0] for p in mol.xy], [p[1] for p in mol.xy]
        bond = 0.6
        at = (x + bond * (mol.xy[0][0] - (min(xs) + max(xs)) / 2), y + bond * (mol.xy[0][1] - (min(ys) + max(ys)) / 2))
        molecules.skeletal(c, mol, at=at, bond=bond)
        c.text((x, low), STRUT + name, color="mutedtext")
