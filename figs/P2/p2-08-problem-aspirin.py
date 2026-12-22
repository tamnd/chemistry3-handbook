"""P2, Chapter 8, fig:pro-problem-aspirin. The model of exr:pro-aspirin: a molecule without a charge goes through the skin of a cell, an ion does not."""

from _p2_08 import PROTON

from chb.figlib import FULL, figure, tint

GREY = "#C9CED6"


@figure("p2-08-problem-aspirin", size=(FULL, 1.7), kind="drawing",
        alt="A wall of oily molecules in two rows runs from top to bottom. On the left are whole molecules of an acid and ions without the proton. "
            "An arrow from a whole molecule goes through the wall. An arrow from an ion ends at the wall. Between the two forms stands a double "
            "arrow with the letters pH.")
def problem_aspirin(c):
    wall = 12.0
    for side, x in ((-1, wall - 0.9), (1, wall + 0.9)):
        for k in range(9):
            y = 0.4 + 0.75 * k
            c.circle((x, y), 0.25, n=30, fill="#E8D9B0", width=0.7)
            for d in (-0.09, 0.09):
                c.segment((x - side * 0.25, y + d), (x - side * 0.85, y + d), width=0.7)

    def molecule(x, y, whole):
        c.circle((x, y), 0.5, n=40, fill=GREY, width=0.9)
        if whole:
            c.circle((x + 0.62, y), 0.24, n=30, fill=tint(PROTON, 0.25), width=0.9)
        else:
            c.segment((x - 0.2, y), (x + 0.2, y), width=1.3)
    molecule(7.6, 5.2, True)
    molecule(7.6, 1.4, False)
    c.arrow((8.9, 5.2), (14.6, 5.2), color="accent", width=1.4)
    c.arrow((8.6, 1.4), (10.6, 1.4), width=1.2)
    molecule(15.6, 5.2, True)
    c.arrow((7.4, 4.3), (7.4, 2.3), width=1.0)
    c.arrow((7.8, 2.3), (7.8, 4.3), width=1.0)
    c.label((7.1, 3.3), r"\mathrm{pH}\,?", pos="left", gap=2)
    c.text((6.6, 5.2), "whole, no charge", pos="left", gap=0)
    c.text((6.6, 1.4), "without its proton, an ion", pos="left", gap=0)
    c.text((17.2, 5.2), "inside the cell", pos="right", gap=0)
