"""M1, Chapter 8, fig:cei-zip. One unit leaves a living chain of acrylic glass, with half arrows."""

from _m1_08 import FULL, GREY, W, figure, lines, molecules, page

STEP = molecules.mechanism("mechanisms/acrylic-radical-loses-a-unit.yaml")


@figure("m1-08-zip-of-an-acrylic", size=(FULL, 1.95), kind="mechanism",
        alt="Left, the end of a chain with two units and one single electron on the last carbon atom. Three half arrows: from the single electron to the bond beside it, from the next bond to the same place, and from this bond to the carbon atom before it. Right, the chain with one unit less and a single electron at its new end, and a molecule of methyl methacrylate.")
def f(c):
    page(c, FULL, 1.95)
    b = 0.72
    y = 3.35
    molecules.state(c, STEP, 1, (0.5, y), bond=b, pairs=())
    c.arrow((5.15, y), (6.15, y), color="ink", width=1.3)
    molecules.state(c, STEP, 2, (6.75, y), bond=b, pairs=())
    lines(c, 2.2, 0.62, ["the living end,", "two units drawn"], GREY)
    lines(c, 7.9, 0.95, ["one unit shorter,", "and living again"], GREY)
    lines(c, 11.6, 0.95, ["the monomer"], GREY)
    assert W > 13
