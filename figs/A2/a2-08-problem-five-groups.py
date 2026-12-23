"""A2, Chapter 8, fig:cpl-five. Five molecules, each with one ringed group."""

from _a2_08 import FULL, GREY, STRUT, draw, figure, molecules, page, ringed

FIVE = (("structures/1-1-dichloroethane.yaml", 2, 1.3), ("structures/1-1-dichloroethane.yaml", 1, 3.8), ("structures/acetone.yaml", 1, 6.35), ("structures/1-3-dibromopropane.yaml", 3, 8.95),
        ("structures/ethoxyethane.yaml", 2, 11.95))


@figure("a2-08-problem-five-groups", size=(FULL, 1.45), aspect="auto", kind="structure",
        alt="Five formulas with the numbers 1 to 5: 1,1-dichloroethane with a ring round the CH group, the same molecule with a ring round the CH3 group, propanone with a ring round one CH3, "
            "1,3-dibromopropane with a ring round the middle CH2, and ethoxyethane with a ring round one CH2 group.")
def five(c):
    page(c, FULL, 1.45)
    for k, (path, n, x) in enumerate(FIVE):
        d = draw(c, molecules.structure(path), x, 1.45, 0.62, letters=(n,))
        ringed(c, d, n, 0.37 if k == 0 else 0.44, shift=((0, -0.14), (-0.16, 0), (-0.16, 0), (0, 0.14), (0, 0.14))[k])
        c.text((x, 3.35), STRUT + str(k + 1), color=GREY)
