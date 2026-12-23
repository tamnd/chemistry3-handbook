"""A2, Chapter 9, fig:exh-check-goes. Five molecules for the question which hydrogens a drop of heavy water takes."""

from _a2_09 import FULL, draw, figure, page, tag

ROWS = (("lactic-acid", 2.0, 3.75), ("acetamide", 6.5, 3.75), ("n-methylethanamide", 10.9, 3.75), ("methyl-ethanoate", 4.1, 1.05),
        ("ethane-1-2-diamine", 9.2, 1.05))


@figure("a2-09-check-what-goes", size=(FULL, 2.05), aspect="auto", kind="structure",
        alt="Five skeletal formulas with the letters A to E. A has an OH on a chain and an acid group. B is an amide with NH2. C is an amide with one NH "
            "and a methyl group on nitrogen. D is an ester. E is a chain of two carbon atoms with an NH2 at each end.")
def goes(c):
    page(c, FULL, 2.05)
    for (name, x, y), letter in zip(ROWS, "ABCDE", strict=True):
        draw(c, name, x, y, bond=0.85)
        tag(c, x - 1.75, y + 0.75, letter)
