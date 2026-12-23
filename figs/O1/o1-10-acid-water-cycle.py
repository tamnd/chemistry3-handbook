"""O1, Chapter 10, fig:alk-acid-cycle. 2-Methylpropene, the oxonium ion and water: the four states of the record."""

from _o1_10 import GREY, POOR, page, ring, state, step, way, words

from chb.figlib import FULL, figure

H = 3.55


@figure("o1-10-acid-water-cycle", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four states. First, 2-methylpropene with an oxonium ion and a molecule of water; an arrow from the double bond to a proton. Second, the tertiary cation; an arrow from "
            "a lone pair of water to the poor carbon atom. Third, the group OH2 with a plus sign; an arrow from a lone pair of the second water to a "
            "proton. Fourth, 2-methylpropan-2-ol and a new oxonium ion.")
def cycle(c):
    page(c, FULL, H)
    m = step("2-methylpropene-and-oxonium")
    assert len({s.mol.charge for s in m.states}) == 1
    show = (1, 2, 3, 4)
    b = 0.82
    state(c, m, 1, 0.5, 7.0, bond=b, letters=show)
    way(c, 5.3, 6.9, 0.95)
    words(c, 5.78, 7.25, "step 1")
    _, at = state(c, m, 2, 7.2, 6.9, bond=b, letters=show)
    ring(c, at(2) + [0.05, 0.02], 0.36, POOR, dash="dashed")
    way(c, 0.2, 2.2, 0.95)
    words(c, 0.68, 2.55, "step 2")
    state(c, m, 3, 1.6, 2.3, bond=b, letters=show)
    way(c, 6.9, 2.2, 0.95)
    words(c, 7.38, 2.55, "step 3")
    state(c, m, 4, 8.3, 2.3, bond=b, letters=show)
    words(c, 9.0, 0.35, "the alcohol", GREY)
    words(c, 11.9, 0.35, "the acid again", GREY)
