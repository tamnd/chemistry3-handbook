"""B2, Chapter 9: helper with an aldehyde."""

from _b2_09 import hand, helper, lines, page, phosphate
from chb.figlib import FULL, figure, molecules


@figure("b2-09-helper-with-an-aldehyde", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="Two drawings of the helper. Both have a ring of six atoms with a nitrogen atom that has a plus charge, a phosphate "
            "group, an O with a minus charge and a methyl group. In the left one a carbon atom above the ring has a double bond to "
            "O. In the right one the same carbon atom has an NH3 group with a plus charge. All other atoms are the same.")
def helper_with_an_aldehyde(c):
    page(c, FULL, 2.55)
    helper(c, (2.6, 2.9))
    helper(c, (9.85, 2.9), full=True)
    molecules.reaction_arrow(c, (6.15, 2.9), "<=>", 0.9)
    lines(c, 2.6, 0.95, ["empty hand", "pyridoxal phosphate"])
    lines(c, 9.85, 0.95, ["full hand", "pyridoxamine phosphate"])
