"""F4, Chapter 10, fig:rin-old-parent. Phenol, 4-methylphenol and BHT: the OH of the parent is at 1."""

from chb.figlib import FULL, figure, molecules

from _f4_ring import (
    COUNT,
    MARK,
    MINUS,
    bonded,
    carried,
    locants,
    molecule,
    page,
    upright,
)

PHENOL = molecules.structure("structures/phenol.yaml")
CRESOL = molecules.structure("structures/4-methylphenol.yaml")
BHT = molecules.structure("structures/bht.yaml")
assert BHT.formula == "C15H24O"
# the record, the way round the ring from the carbon with OH, the two lines under it, the place of its middle
ROWS = ((PHENOL, (2, 3, 4, 5, 6, 7), "phenol", "", 1.9), (CRESOL, (5, 7, 8, 2, 3, 4), "4-methylphenol", "\\textit{p}-cresol", 5.7),
        (BHT, (9, 11, 16, 2, 3, 4), "2,6-di-\\textit{tert}-butyl-4-methylphenol", "BHT, E321", 10.4))
assert [carried(m, w) for m, w, *_ in ROWS] == [[1], [1, 4], [1, 2, 4, 6]]


@figure("f4-10-old-parent-new-child", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="Three rings with an OH group at the top, at place 1. Phenol has no other group. 4-Methylphenol has a methyl group at place 4, "
            "opposite. 2,6-Di-tert-butyl-4-methylphenol, BHT, has in addition a carbon with three methyl groups at the places 2 and 6.")
def old_parent_new_child(c):
    page(c, FULL, 2.1)
    for mol, way, name, short, x in ROWS:
        bonded(mol, way)
        oh = next(m + 1 for m in mol._near(way[0] - 1) if mol.atoms[m].symbol == "O")
        d = molecule(c, upright(mol, oh, way[0]), (x, 3.2), bond=0.72, around=way)
        on = carried(mol, way)
        locants(c, d, {way[k - 1]: str(k) for k in on}, colour=COUNT, lit={way[0]: MINUS}, inside=0.32)
        c.text((x, 0.95), rf"\strut \textbf{{{name}}}", color=MARK)
        c.text((x, 0.45), rf"\strut {short}", color="mutedtext")
