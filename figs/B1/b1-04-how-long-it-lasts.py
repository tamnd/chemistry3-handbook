"""B1, Chapter 4, fig:pep-life. The half life of a whole chain in plain water: 400 years divided by the number of links."""

import math

from _b1 import page
from _b1_03 import graph
from chb.figlib import WIDE, figure


@figure("b1-04-how-long-it-lasts", size=(WIDE, 2.9), kind="graph",
        alt="A graph with powers of ten on both axes: years until half of the chains have a cut, from 0.1 to 1000, against the number of links from 1 to 1000. "
            "The line falls straight. One link lasts 400 years, the 75 links of ubiquitin 5.3 years, and the 299 links of a mean protein 1.3 years.")
def draw(c):
    page(c, WIDE, 2.9)
    at = graph(c, 1.6, 1.3, 8.4, 5.1, (0, 3), (-1, 3), range(4), range(-1, 4), "number of links", "years until half of the chains are cut",
               fx=lambda v: str(10 ** v), fy=lambda v: "0.1" if v < 0 else str(10 ** v))
    lg = math.log10
    c.path([at(0, lg(400)), at(3, lg(0.4))], color="accent", width=1.8)
    assert (f"{400 / 75:.1f}", f"{400 / 299:.1f}") == ("5.3", "1.3")
    for n, words, side in ((1, "one link: 400 years", "above right"), (75, "ubiquitin: 5.3 years", "above right"), (299, "300 residues: 1.3 years", "below left")):
        c.circle(at(lg(n), lg(400 / n)), 0.09, n=30, fill="ink", color=None)
        c.text(at(lg(n), lg(400 / n)), words, pos=side, gap=5)
