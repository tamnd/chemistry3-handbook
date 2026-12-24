"""B1, Chapter 4, fig:pep-chains. The number of chains with N residues, 20 to the power of N, on a scale of powers of ten."""

import math

from _b1 import page
from _b1_03 import graph
from chb.figlib import WIDE, figure


@figure("b1-04-count-of-chains", size=(WIDE, 2.9), kind="graph",
        alt="A graph of the number of chains against the number of residues from 0 to 80, on a scale of powers of ten up to 10 to the 100. The line is straight. "
            "At 5 residues it is 3.2 million, and at 76 residues, the length of ubiquitin, it is 10 to the 98.9.")
def draw(c):
    page(c, WIDE, 2.9)
    p = math.log10(20)
    assert 20 ** 5 == 3_200_000 and f"{76 * p:.1f}" == "98.9"
    at = graph(c, 1.6, 1.3, 8.4, 5.1, (0, 80), (0, 104), range(0, 81, 20), range(0, 101, 20), "number of residues", "number of different chains",
               fy=lambda v: f"$10^{{{v}}}$" if v else "$1$")
    c.path([at(0, 0), at(80, 80 * p)], color="accent", width=1.8)
    for n, words, side in ((5, "5 residues: 3,200,000", "right"), (76, "ubiquitin, 76 residues", "left")):
        c.circle(at(n, n * p), 0.09, n=30, fill="ink", color=None)
        c.text(at(n, n * p), words, pos=side, gap=7)
