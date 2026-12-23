"""O1, Chapter 4, fig:psh-acid-back. Four states of a mechanism: a proton goes in and a proton comes out."""

from _o1 import both
from _o1_04 import page, ring, state, step, words

from chb.figlib import FULL, figure

H = 3.6


@figure("o1-04-acid-comes-back", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four states in a circle. 1: an alcohol with three carbon groups at the carbon atom that has OH, and an oxonium "
            "ion, with two arrows for the proton. 2: the oxygen atom of the alcohol has three lines and a plus sign, and an "
            "arrow takes the pair of the line between carbon and oxygen to oxygen. 3: carbon has three lines and a plus sign, "
            "and water takes a proton from a CH2 group, whose pair becomes the second line of a double bond. 4: "
            "2-methylpropene, water and an oxonium ion. The oxonium ions of the states 1 and 4 have a ring.")
def acid_comes_back(c):
    page(c, FULL, H)
    m = step("tertiary-alcohol-loses-water")
    for k, x, y in ((1, 0.35, 7.0), (2, 7.4, 7.0), (3, 7.4, 2.2), (4, 0.35, 2.2)):
        d, at = state(c, m, k, x, y, bond=0.85, letters=(4,) if k in (1, 2, 3) else ())
        words(c, x, y + 1.75, f"{k}", "accent")
        if k in (1, 4):
            ring(c, at(9) + [0.0, 0.0], 0.36, "accent", dash="dashed")
    both(c, (6.15, 7.0), 0.85)
    both(c, (6.15, 2.2), 0.85)
    c.path([(10.0, 5.0), (10.0, 4.3)], color="ink", width=0.8, arrow="->")
    c.path([(10.2, 4.3), (10.2, 5.0)], color="ink", width=0.8, arrow="->")
