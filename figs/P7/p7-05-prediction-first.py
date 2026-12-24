"""P7, Chapter 5, fig:nst-prediction-first. The voltage of the cell with one acid by three theories."""

import math

from _p7 import page
from _p7_05 import graph, say, volts

from chb.figlib import FULL, figure

TICKS = (0.001, 0.01, 0.1)


@figure("p7-05-prediction-first", size=(FULL, 2.7), kind="graph",
        alt="The voltage of the cell against the molality from 0.0005 to 0.1, in powers of ten. Three curves fall from about 0.61 volts to 0.34 to 0.36. They lie on each other at "
            "the left and open a little at the right: the limiting law is the highest and no cloud the lowest.")
def curves(c):
    page(c, FULL, 2.7)
    f = graph(c, (math.log10(0.0005), -1), (0.3, 0.65), (1.5, 1.3, 10.7, 6.0), [math.log10(t) for t in TICKS], (0.3, 0.4, 0.5, 0.6), "molality, mol/kg", "voltage, V",
              xl=[f"{t:g}" for t in TICKS])
    for a, words, dash, w, dy in ((0, "limiting law", "dashed", 1.1, 0.27), (0.5, "size 0.50 nm", "solid", 1.7, 0.0), (None, "no cloud", "dash dot", 1.1, -0.27)):
        f.curve(lambda x, a=a: volts(10**x, a) / 1000, dash=dash, width=w, color="accent" if a == 0.5 else "ink")
        p = f(-1, volts(0.1, a) / 1000)
        say(c, (p[0], p[1] + dy), words, gap=4, color="accent" if a == 0.5 else "ink")
