"""P2, Chapter 7, fig:cat-sugar-splits. Cane sugar and water become glucose and fructose. The rings are signs for the two halves."""

import math

from _p2_07 import MARK, PEROXIDE, YEAST

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"
LEFT = {"C": 12, "H": 22 + 2, "O": 11 + 1}
assert LEFT == {"C": 6 + 6, "H": 12 + 12, "O": 6 + 6}


def ring(c, x, y, n, colour, name):
    turn = math.pi / n if n == 6 else math.pi / 2
    c.path([(x + 0.85 * math.cos(turn + 2 * math.pi * i / n), y + 0.85 * math.sin(turn + 2 * math.pi * i / n)) for i in range(n)],
           closed=True, color=colour, width=1.2, fill=tint(colour, 0.7))
    c.text((x, y - 1.0), name, pos="below", color=colour, gap=2)


@figure("p2-07-sugar-splits", size=(FULL, 1.45), kind="drawing",
        alt="On the left a ring of six and a ring of five, joined by an oxygen atom, and a water molecule. An arrow with the word invertase. On the right the "
            "two rings are apart, each with an OH group where the bridge was.")
def sugar_splits(c):
    ring(c, 0.9, 0, 6, YEAST, "glucose half")
    ring(c, 4.1, 0, 5, MARK, "fructose half")
    c.segment((1.72, 0), (2.25, 0), width=1.2)
    c.segment((2.75, 0), (3.3, 0.1), width=1.2)
    c.label((2.5, 0), r"\mathrm{O}", pos="center", gap=0)
    c.text((5.6, 0), "+", pos="center")
    ch.molecule(c, (6.6, 0), "H2O", r=0.36)
    c.arrow((7.7, 0), (9.6, 0), color=PEROXIDE, width=1.3)
    c.text((8.65, 0.1), "invertase", pos="above", gap=3)
    ring(c, 10.9, 0, 6, YEAST, "glucose")
    c.segment((11.72, 0), (12.1, 0), width=1.2)
    c.label((12.12, 0), r"\mathrm{OH}", pos="right", gap=1)
    c.label((14.0, 0), r"\mathrm{HO}", pos="center", gap=0)
    c.segment((14.4, 0.02), (14.75, 0.1), width=1.2)
    ring(c, 15.5, 0, 5, MARK, "fructose")
