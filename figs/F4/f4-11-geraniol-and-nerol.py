"""F4, Chapter 11, fig:han-geraniol. Geraniol and nerol with the higher group of each end marked."""

from _f4_11 import BAD, GOOD, PLACE, e_or_z, ends_of, note, page
from _f4_skel import dots, skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"


@figure("f4-11-geraniol-and-nerol", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Skeletal formulas of geraniol and nerol. At the double bond beside the CH2OH group a dot marks the higher neighbour of each end. "
            "In geraniol the two dots are on opposite sides, and in nerol on the same side. The other double bond ends in two CH3 groups "
            "and has no letter.")
def two_alcohols(c):
    page(c, FULL, 1.75)
    for path, x, name, want in (("structures/geraniol.yaml", 3.4, "geraniol", "E"), ("structures/nerol.yaml", 10.1, "nerol", "Z")):
        mol = molecules.structure(path)
        assert e_or_z(mol, 7, 9) == want and e_or_z(mol, 2, 4) is None and mol.formula == "C10H18O"
        d = skeleton(c, mol, (x, 2.7), 0.72)
        dots(c, d, [k.index + 1 for k in ends_of(mol, 7, 9)], PLACE[1], 0.11)
        note(c, (x - 0.4, 0.4), name, "ink")
        c.text((x + 0.75, 0.4), rf"\strut \emph{{\textbf{{{want}}}}}", color=GOOD if want == "Z" else BAD)
