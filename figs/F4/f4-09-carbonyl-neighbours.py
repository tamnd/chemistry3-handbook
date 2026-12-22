"""F4, Chapter 9, fig:grp-neighbours. One C=O with five neighbours: five groups and five endings."""

from _f4_groups import KINDS, ending, groups, page, skeleton, tint

from chb.figlib import FULL, figure, molecules

FIVE = ((molecules.structure("structures/ethanal.yaml"), "aldehyde", "H", "ethanal", "al"),
        (molecules.structure("structures/acetone.yaml"), "ketone", "C", "propan-2-one", "one"),
        (molecules.structure("structures/ethanoic-acid.yaml"), "acid", "OH", "ethanoic acid", "oic acid"),
        (molecules.structure("structures/methyl-ethanoate.yaml"), "ester", "O", "methyl ethanoate", "oate"),
        (molecules.structure("structures/acetamide.yaml"), "amide", "NH$_2$", "ethanamide", "amide"))
SAY = {"aldehyde": "a hydrogen", "ketone": "a carbon", "acid": "an OH", "ester": "an O with a chain", "amide": "a nitrogen"}


@figure("f4-09-carbonyl-neighbours", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Five drawings in a row with the same CH3 and C=O on the left. The neighbour on the right is, in turn, H, C, OH, "
            "O with a chain, and NH2. Under them stand the names of the groups, aldehyde, ketone, acid, ester and amide, and "
            "the names ethanal, propanone, ethanoic acid, methyl ethanoate and ethanamide.")
def carbonyl_neighbours(c):
    page(c, FULL, 1.95)
    for k, (mol, kind, side, name, tail) in enumerate(FIVE):
        x = 1.35 + 2.69 * k
        assert [g for g, _ in groups(mol)] == [kind] and mol.smiles.startswith("CC(") or kind == "aldehyde"
        colour = KINDS[kind].colour
        c.rounded_rect(x - 1.27, 0.12, x + 1.27, 4.8, 0.1, fill="white", color=tint(colour, 0.5), width=0.8)
        c.text((x, 4.45), rf"\strut {KINDS[kind].name}", color=colour)
        mid = (x - 0.2, 2.45)
        left, top, right = (mid[0] - 0.62, mid[1] - 0.36), (mid[0], mid[1] + 0.72), (mid[0] + 0.62, mid[1] - 0.36)
        c.segment(mid, left, width=0.9)
        for s in (-0.05, 0.05):
            c.segment((mid[0] + s, mid[1]), (mid[0] + s, mid[1] + 0.5), width=0.9)
        c.text(top, r"\strut O", color="#B91C1C")
        c.circle((right[0] + (0.12 if kind == "amide" else 0), right[1]), 0.33 if kind == "amide" else 0.25, fill=tint(colour, 0.72), color=None)
        c.segment(mid, (mid[0] + 0.42, mid[1] - 0.245), width=0.9)
        c.text((right[0] + (0.12 if kind == "amide" else 0), right[1]), rf"\strut {side}", color=colour)
        if kind == "ester":
            c.segment((right[0] + 0.18, right[1] + 0.1), (right[0] + 0.55, right[1] + 0.32), width=0.9)
        ending(c, (x, 1.15), name, tail, kind, size="footnotesize")
        c.text((x, 0.55), rf"\strut {SAY[kind]}", color="mutedtext", size="footnotesize")
