"""O1, Chapter 13, fig:oxy-opens-base. Methoxide opens 2,2-dimethyloxirane at the carbon atom with two hydrogen atoms."""

from _o1_13 import lines, page, state, step, words

from chb.figlib import FULL, figure, molecules

H = 2.7
M = step("methoxide-opens-dimethyloxirane")


@figure("o1-13-opens-with-base", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three states. 1: a lone pair of a methoxide ion goes to the CH2 of 2,2-dimethyloxirane, and the pair of the bond between this carbon atom and oxygen goes to oxygen. 2: the "
            "alkoxide takes a proton from methanol. 3: 1-methoxy-2-methylpropan-2-ol and a new methoxide ion.")
def opens_with_base(c):
    page(c, FULL, H)
    b = 0.86
    d, _ = state(c, M, 1, 0.6, 5.0, bond=b)
    molecules.reaction_arrow(c, (d.box[2] + 0.35, 5.0), "->", 0.9)
    e, _ = state(c, M, 2, d.box[2] + 1.65, 5.0, bond=b)
    molecules.reaction_arrow(c, (0.6, 1.7), "<=>", 0.9)
    f, _ = state(c, M, 3, 1.95, 1.7, bond=b)
    for k, (x, y) in enumerate(((0.35, 6.4), (e.box[0] - 0.1, 6.4), (1.95, 3.1)), 1):
        words(c, x, y, f"{k}", "accent")
    lines(c, 8.1, 1.7, ["The partner sits on the CH$_2$,", "and methoxide is there again."], "mutedtext", "right")
    assert max(e.box[2], f.box[2]) < 13.4, (e.box, f.box)
