"""F4, Chapter 5, fig:ske-charge. A carbon with a charge has one hydrogen less than the rule for a neutral one gives."""

from _f4_skel import COUNT, MARK, bonds, centred, page, ray, zigzag

from chb.figlib import WIDE, figure, molecules

METHANE = molecules.structure("structures/methane.yaml")
CATION = molecules.structure("structures/methyl-cation.yaml")
ANION = molecules.structure("structures/methyl-anion.yaml")
assert [m.atoms[0].h for m in (METHANE, CATION, ANION)] == [4, 3, 3]


@figure("f4-05-charge-changes-count", size=(WIDE, 2.75), aspect="auto", kind="structure",
        alt="Three columns. Above are methane with four hydrogens, the ion CH3 with a plus and no lone pair, and the ion CH3 with a minus "
            "and one lone pair. Below is a corner with two lines in each case: without a charge it hides 2 hydrogens, with a plus 1, "
            "and with a minus 1.")
def charge_changes_count(c):
    page(c, WIDE, 2.75)
    for x, mol, sign, words, h in ((1.85, METHANE, "", "no charge", 2), (5.4, CATION, "+", "plus: 3 bonds", 1),
                                   (8.95, ANION, "-", "minus: 3 bonds, 1 pair", 1)):
        centred(c, (x, 5.35), lambda cc, at, mol=mol: molecules.lewis(cc, mol, at))
        c.text((x, 3.85), r"\strut " + words, color="mutedtext")
        at = zigzag((x - 0.75, 2.0), 3, bond=0.87)
        bonds(c, at, [(0, 1), (1, 2)])
        c.circle(at[1], 0.095, n=30, fill=MARK, color="white", width=0.8)
        if sign:
            c.label(ray(at[1], 90, 0.3), "+" if sign == "+" else "-", pos="center", color=MARK)
        c.text((x, 1.1), rf"\strut 2 lines, {h} H hidden", color=COUNT)
    c.text((5.4, 0.4), r"\strut the corner in the middle, in a chain of three", color="mutedtext")
