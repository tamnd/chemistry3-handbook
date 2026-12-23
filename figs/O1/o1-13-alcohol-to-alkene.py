"""O1, Chapter 13, fig:oxy-to-alkene. 2-Methylpropan-2-ol loses water in three steps, and the acid comes back."""

from _o1_13 import page, state, step, way, words

from chb.figlib import FULL, figure, molecules

H = 3.2
M = step("tertiary-alcohol-loses-water")


@figure("o1-13-alcohol-to-alkene", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four states. 1: a lone pair of 2-methylpropan-2-ol takes a proton from an oxonium ion. 2: the bond between carbon and oxygen breaks, and water leaves with its "
            "pair. 3: a flat cation with a plus sign on carbon; a molecule of water takes a proton from a neighbour carbon atom, and the pair of this bond moves "
            "to the middle. 4: 2-methylpropene, water and an oxonium ion.")
def alcohol_to_alkene(c):
    page(c, FULL, H)
    for k, (x, y) in enumerate(((0.75, 6.1), (7.7, 6.1), (0.75, 1.75), (7.7, 1.75)), 1):
        d, _ = state(c, M, k, x, y, bond=0.82)
        words(c, x - 0.4, y + 1.35, f"{k}", "accent")
        if k in (1, 3):
            molecules.reaction_arrow(c, (d.box[2] + 0.35, y), "<=>", 0.85)
        assert d.box[2] < 13.4
    words(c, 13.1, 4.0, "the acid takes part and comes back", "mutedtext", "left")
