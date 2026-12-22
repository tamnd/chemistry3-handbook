"""F1, Chapter 10, fig:wav-lab-chains. The eight arrows of the lab, turned for two runners and laid tip to tail."""

from itertools import pairwise

import numpy as np

from _f1_10 import FIRST, SECOND
from _f1_10c import turned

from chb.figlib import FULL, figure

GOOD, BAD = turned(-3), turned(1)
assert round(abs(GOOD.sum()), 1) == 16.1 and round(abs(BAD.sum()), 1) == 0.2


@figure("f1-10-lab-chains", size=(FULL, 2.3), kind="graph",
        alt="Two chains of eight arrows. Left: the arrows climb to a narrow loop and come down again, and the end is 16.1 to the right "
            "of the start. Right: the arrows go to and fro, and the chain ends where it began.")
def lab_chains(c):
    for x0, chain, words, colour in ((0, GOOD, "(a) the runner at −424 Hz", FIRST), (20.5, BAD, "(b) the runner at +141 Hz", SECOND)):
        z = np.concatenate([[0], np.cumsum(chain)])
        for a, b in pairwise(z):
            c.arrow((x0 + a.real, a.imag), (x0 + b.real, b.imag), color=colour, width=1.2)
        c.point((x0, 0), color="ink", r=3)
        c.text((x0 + (8 if x0 == 0 else 2.5), 9.2), words, pos="center", gap=0)
    c.arrow((0, 0), (GOOD.sum().real, GOOD.sum().imag), color="ink", width=2.0)
    c.text((8, 0.3), "sum: 16.1", pos="below", gap=6)
    c.text((23, -3.2), "sum: 0.2", pos="below", gap=4)
    c.view(-1.5, 29.5, -4.6, 10)
