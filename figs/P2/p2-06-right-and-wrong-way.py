"""P2, Chapter 6, fig:fas-right-and-wrong-way. NO must bring its nitrogen to the ozone, because the new bond is N-O."""

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


def balls(c, at, molecules, r=0.8):
    """Molecules (species, x, y, turn) with their places counted from x = at."""
    for species, x, y, turn in molecules:
        ch.molecule(c, (at + x, y), species, r=r, turn=turn, show="symbol")


@figure("p2-06-right-and-wrong-way", size=(FULL, 2.0), kind="particles",
        alt="Two rows. Above, NO comes to ozone with its N atom in front: the N takes an O atom, and NO2 and O2 leave. "
            "Below, NO comes with its O atom in front: here the two molecules bounce apart as they were, and a new bond is rarer.")
def right_and_wrong_way(c):
    ch.conserved({"NO": 1, "O3": 1}, {"NO2": 1, "O2": 1})
    for y, turn, after, words, end in (
            (5.2, 180, (("NO2", 0.4, 0.31, 0), ("O2", 5.4, 0.3, 25)), "the N in front", "a new bond of N and O"),
            (0, 0, (("NO", -0.6, -0.1, -25), ("O3", 5.4, 0.31, 15)), "the O in front", "a new bond is rarer")):
        balls(c, 0, (("NO", 0, y, turn), ("O3", 5.6, y + 0.31, 0)))
        c.arrow((1.9, y), (3.6, y), color="accent", width=1.2)
        c.arrow((9.4, y), (12.6, y))
        balls(c, 16, [(s, x, y + dy, t) for s, x, dy, t in after])
        c.text((2.8, y - 1.9), words, pos="center")
        c.text((18.7, y - 1.9), end, pos="center")
