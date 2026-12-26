"""M1, Chapter 1, fig:btl-answer-which-unit. Two copies of R and two copies of P, side by side."""

from _m1_01 import RIGHT, WRONG, Strip, cross, hook, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

P = ["C", "C", "O", "CO", "P", "CO", "O"]
R = ["O", *P]


@figure("m1-01-answer-which-unit", size=(FULL, 3.2), kind="structure",
        alt="Top: two copies of R in a row. At the place where they meet, two oxygen atoms are bonded to each other, marked with a red cross. Bottom: two copies of P. At the place where they meet, an oxygen atom is bonded to a CH2 group, marked with a green hook.")
def two(c):
    page(c, FULL, 3.2)
    for y, unit, name, colour, mark in ((5.6, R, "R", WRONG, cross), (1.9, P, "P", RIGHT, hook)):
        n = len(unit)
        s = Strip(c, unit * 2, 6.73, y, bond=0.62, turn="level", centre=True)
        x, z = s.cut(n)
        c.circle((x, z), 0.5, n=40, fill=tint(colour, 0.8), color=colour, width=0.9, layer=FILL)
        mark(c, x, z + 0.85)
        words(c, 0.45, y + 0.6, name, "accent")
