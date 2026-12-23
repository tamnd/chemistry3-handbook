"""E1, Chapter 8, fig:lau-tea. A row of ten double bonds, and the two short rows that one cut makes. The two cups keep their colours."""

from _e1 import page
from _e1_08 import STRUT, cup, polyene

from chb.figlib import FULL, figure

COLOURS = "real"
N, CUT = 10, 5
assert (CUT, N - CUT - 1) == (5, 4)


@figure("e1-08-tea-loses-colour", size=(FULL, 2.05), kind="structure",
        alt="Top: a zigzag of twenty carbon atoms with ten double bonds in turn with single ones, and a cup of brown liquid. Bottom: the sixth double bond is now a "
            "single bond with an OH at each end. Rows of five and four double bonds are left, and the cup is colourless.")
def tea(c):
    page(c, FULL, 2.05)
    for y, out, words, fill in ((3.7, (), "ten double bonds in one row", "#A9713A"), (1.35, (CUT,), "a row of five and a row of four", "#F1F7FB")):
        polyene(c, (0.4, y), N, step=0.5, rise=0.15, out=out)
        c.text((5.1, y + (-1.0 if out else 0.75)), STRUT + words)
        cup(c, 11.0, y - 0.75, 1.3, 1.5, 0.72, fill=fill)
    c.arrow((4.1, 3.05), (4.1, 2.72), width=1.1)
    c.text((4.35, 2.88), STRUT + "the bleach takes electrons from one bond", pos="right", gap=0, color="mutedtext")
    c.text((11.65, 4.85), STRUT + "blue light is taken")
    c.text((11.65, 0.25), STRUT + "it lets blue light pass")
