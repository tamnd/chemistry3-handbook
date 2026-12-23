"""O1, Chapter 13, fig:oxy-opens-acid. Methanol opens 2,2-dimethyloxirane with a proton at the branched carbon atom."""

from _o1_13 import page, state, step, words

from chb.figlib import FULL, figure, molecules

H = 3.3
M = step("methanol-opens-protonated-dimethyloxirane")


@figure("o1-13-opens-with-acid", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four states. 1: the oxygen atom of 2,2-dimethyloxirane takes a proton. 2: a lone pair of methanol goes to the carbon atom with two methyl groups, and the bond between this atom "
            "and the oxygen atom with the plus sign breaks. 3: methanol takes a proton from the new group. 4: 2-methoxy-2-methylpropan-1-ol, and the acid is there again.")
def opens_with_acid(c):
    page(c, FULL, H)
    b = 0.76
    d1, _ = state(c, M, 1, 0.5, 6.1, bond=b)
    molecules.reaction_arrow(c, (d1.box[2] + 0.3, 6.1), "<=>", 0.85)
    d2, _ = state(c, M, 2, d1.box[2] + 1.45, 6.1, bond=b)
    molecules.reaction_arrow(c, (d2.box[2] + 0.3, 6.1), "->", 0.85)
    d3, _ = state(c, M, 3, 0.5, 1.9, bond=b)
    molecules.reaction_arrow(c, (d3.box[2] + 0.3, 1.9), "<=>", 0.85)
    d4, _ = state(c, M, 4, d3.box[2] + 1.45, 1.9, bond=b)
    for k, (d, y) in enumerate(((d1, 7.85), (d2, 7.85), (d3, 3.65), (d4, 3.65)), 1):
        words(c, d.box[0] - 0.05, y, f"{k}", "accent")
    assert max(d2.box[2], d4.box[2]) < 13.4, (d2.box, d4.box)
