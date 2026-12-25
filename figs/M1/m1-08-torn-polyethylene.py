"""M1, Chapter 8, fig:cei-torn. A bond in polyethylene tears, and an end takes a hydrogen atom from a chain nearby."""

from _m1_08 import FULL, GREY, figure, lines, molecules, page

STEP = molecules.mechanism("mechanisms/polyethylene-tears-and-takes-a-hydrogen.yaml")


@figure("m1-08-torn-polyethylene", size=(FULL, 2.0), kind="mechanism",
        alt="Three states. First, a piece of a chain above a second chain; two half arrows open a bond in the middle of the upper chain. Second, two pieces with a single electron each; the left end takes a hydrogen atom from the chain below, with three half arrows. Third, the left piece is closed, and the lower chain has a single electron in its middle.")
def f(c):
    page(c, FULL, 2.0)
    b, y = 0.7, 4.0
    for k, x in enumerate((0.35, 4.75, 9.55)):
        molecules.state(c, STEP, k + 1, (x, y), bond=b, pairs=())
    c.arrow((3.75, y), (4.45, y), color="ink", width=1.3)
    c.arrow((8.55, y), (9.25, y), color="ink", width=1.3)
    for x, t in ((1.9, ["a bond tears"]), (6.5, ["an end takes", "a hydrogen atom"]), (11.3, ["one end is closed, a chain", "is open in its middle"])):
        lines(c, x, 0.7, t, GREY)
