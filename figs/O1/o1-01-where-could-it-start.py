"""O1, Chapter 1, fig:car-where-start. A chain of four carbons and a chain of four oxygens, with every lone pair."""

from _o1_01 import STRUT, WRONG, page, read, whole, ray

from chb.figlib import FULL, figure


@figure("o1-01-where-could-it-start", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Left, butane with a letter for each atom: four carbon atoms, ten hydrogen atoms and thirteen lines, and no lone pair. Right, four "
            "oxygen atoms in a row with a hydrogen at each end. Each oxygen atom has two lone pairs, eight in all.")
def where(c):
    page(c, FULL, 1.75)
    mol = read("butane").with_hydrogens()
    assert len(mol.atoms) == 14 and len(mol.bonds) == 13
    whole(c, read("butane"), (3.1, 2.75), 0.82)
    c.text((3.1, 0.72), STRUT + "a chain of carbon")
    c.text((3.1, 0.25), STRUT + "no lone pair, no gap", color="mutedtext")
    c.segment((6.75, 0.4), (6.75, 4.1), color="light", width=0.8)
    b, x = 0.95, 7.65
    letters = "HOOOOH"
    at = [(x + k * b, 2.75) for k in range(6)]
    pairs = 0
    for k, s in enumerate(letters):
        if k:
            c.segment(ray(at[k - 1], 0, 0.21), ray(at[k], 180, 0.21), width=1.1)
        c.text(at[k], s)
        if s == "O":
            for deg in (90, 270):
                pairs += 1
                m = ray(at[k], deg, 0.28)
                c.polygon([(m[0] - 0.19, m[1] - 0.09), (m[0] + 0.19, m[1] - 0.09), (m[0] + 0.19, m[1] + 0.09), (m[0] - 0.19, m[1] + 0.09)], fill="#FBE3E9", color=None)
                for e in (-1, 1):
                    c.circle((m[0] + 0.085 * e, m[1]), 0.05, n=20, fill=WRONG, color=None)
    assert pairs == 8 and 4 * 6 + 2 == 2 * (5 + pairs)
    c.text((10.0, 0.72), STRUT + "a chain of oxygen")
    c.text((10.0, 0.25), STRUT + "eight lone pairs on four atoms", color=WRONG)
