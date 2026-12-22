"""F4, Chapter 4, fig:cpx-square. The cis and the trans form of [PtCl2(NH3)2], with the angle between the chlorines."""

from _f4_complex import page, square
from _f4_tags import MARK

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-square-two-ways", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Two squares with platinum in the middle. Left, cis: the two chlorines are at the two upper corners, with 90 degrees "
            "between them, and the ammonia at the two lower ones. Right, trans: the chlorines are at two corners across from "
            "each other, 180 degrees apart, and so are the ammonia.")
def square_two_ways(c):
    page(c, FULL, 1.75)
    for x, ligands, a0, a1, words, name in ((3.5, ("Cl", "Cl", "NH3", "NH3"), 45, 135, r"90^\circ", "cis"),
                                            (9.9, ("Cl", "NH3", "Cl", "NH3"), -45, 135, r"180^\circ", "trans")):
        y = 2.45
        c.arc((x, y), 0.62, a0, a1, color=MARK, width=1.6)
        square(c, x, y, "Pt", ligands, s=1.5, r=0.43, m=0.38, frame=True)
        c.label((x, y + 0.92) if name == "cis" else (x + 1.62, y), words, pos="center", color=MARK)
        c.text((x, 0.35), rf"\strut \textit{{{name}}}", color=MARK)
