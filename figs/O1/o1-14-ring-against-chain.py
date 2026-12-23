"""O1, Chapter 14, fig:map-ring-share. The share of rings against the concentration, for rings of five, seven and eight."""

import math

import numpy as np
from _o1_14 import INKS

from chb.figlib import FULL, figure

C = {5: 1.6e3, 7: 5.51e-2, 8: 5.66e-4}        # mol/L, weathers2005, Table 3.1


def share(ring, conc):
    return 100 * C[ring] / (C[ring] + conc)


@figure("o1-14-ring-against-chain", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The share of rings at the start, in percent, against the concentration from 0.00001 to 1 mol per litre, with ten times more at "
            "each mark. The curve of the ring of five stays at 100. The curve of the ring of seven begins at 100 and falls to 36 at "
            "0.1 and 5 at 1. The curve of the ring of eight begins at 98 and falls to 36 at 0.001 and to nearly 0 at 0.1.")
def ring_against_chain(c):
    c.view(-5.75, 0.95, -27, 112)
    for y in (25, 50, 75, 100):
        c.segment((-5, y), (0, y), color="light", width=0.5)
    c.axes(-5, 0, 0, 100, xlabel="", ylabel=r"\text{share of rings, \%}", xticks=range(-5, 1),
           yticks=(0, 25, 50, 75, 100), xticklabels=["0.00001", "0.0001", "0.001", "0.01", "0.1", "1"], origin=(-5, 0), over=0.0)
    c.text((-2.5, -20), "concentration in mol/L, ten times more at each mark", color="mutedtext")
    for k, (ring, at) in enumerate(((5, 0), (7, -1.0), (8, -3.0))):
        c.path([(t, share(ring, 10 ** t)) for t in np.linspace(-5, 0, 201)], color=INKS[k], width=1.5)
        if ring > 5:
            y = share(ring, 10 ** at)
            c.point((at, y), color=INKS[k], r=2.0)
            c.text((at + 0.08, y + 3), f"{y:.0f} \\%", pos="right", color=INKS[k])
    for t, w, k in (((0.08, 99), "ring of 5", 0), ((-1.85, 86), "ring of 7", 1), ((-3.75, 86), "ring of 8", 2)):
        c.text(t, w, pos="right", color=INKS[k])
