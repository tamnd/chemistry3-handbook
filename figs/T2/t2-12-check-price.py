"""T2, Chapter 12, fig:mbr-check-price. Four invented stores on the line of the first drop, for the check questions."""

import math

from _t2 import BACK, GREY, MARK, WATER, page, says, tint, words
from _t2_01 import graph, ten
from _t2_12 import first

from chb.figlib import FULL, figure


@figure("t2-12-check-price", size=(FULL, 2.6), kind="graph",
        alt="A falling straight line of the least work against the share in powers of ten, with four points: C at the smallest "
            "share, then D, then B, and A at the largest share.")
def views(c):
    page(c, FULL, 2.6)
    g = graph(c, (1.4, 1.5, 12.6, 5.5), (-5, 0), (0, 30), [], [0, 10, 20, 30], "share of the substance in the store", "least work in kJ for the first mole")
    for k in range(-5, 1):
        c.segment(g(k, 0), g(k, 30), color=tint(GREY, 0.65), width=0.5, layer=BACK)
        words(c, g(k, 0)[0], 1.2, "0.001" if k == -3 else ten(k))
    c.path([g(-5, first(1e-5)), g(0, 0)], color=WATER, width=2.0)
    for name, x in (("A", 0.30), ("B", 0.02), ("C", 0.0001), ("D", 0.001)):
        p = g(math.log10(x), first(x))
        c.circle(p, 0.11, fill="white", color="ink", width=1.4, layer=MARK)
        words(c, p[0] + 0.28, p[1] + 0.32, name)
    says(c, 13.2, 0.35, "invented shares, computed line")
