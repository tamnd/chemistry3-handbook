"""A2, Chapter 8, fig:cpl-check-lines. Four molecules, each with one ringed group."""

from _a2_08 import FULL, GREY, STRUT, draw, figure, molecules, page, ringed

FOUR = (("structures/bromoethane.yaml", 1), ("structures/2-bromopropane.yaml", 1), ("structures/butan-2-one.yaml", 4), ("structures/1-3-dibromopropane.yaml", 2))


@figure("a2-08-check-number-of-lines", size=(FULL, 1.35), aspect="auto", kind="structure",
        alt="Four formulas side by side, A to D: bromoethane with a ring round its CH3, 2-bromopropane with a ring round one CH3, butan-2-one with a ring "
            "round the CH3 beside the C=O group, and 1,3-dibromopropane with a ring round one of the CH2 groups at the ends.")
def check(c):
    page(c, FULL, 1.35)
    for k, (path, n) in enumerate(FOUR):
        x = (1.6, 4.5, 7.6, 11.2)[k]
        mol = molecules.structure(path)
        d = draw(c, mol, x, 1.45, 0.75, letters=(n,))
        ringed(c, d, n, 0.55, shift=((-0.2, 0), (-0.2, 0), (0.2, 0), (0.0, -0.17))[k])
        c.text((x - (1.2, 1.1, 1.3, 1.6)[k], 3.05), STRUT + "ABCD"[k], color=GREY)
