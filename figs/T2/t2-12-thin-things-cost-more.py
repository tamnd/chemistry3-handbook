"""T2, Chapter 12, fig:mbr-thin-things-cost-more. The least work for the first mole against the share in the store, with three stores."""

import math

from _t2 import BACK, GREY, MARK, MOLECULES, WATER, page, says, tint, words
from _t2_01 import graph, ten
from _t2_12 import carbon, first

from chb.figlib import FULL, figure


@figure("t2-12-thin-things-cost-more", size=(FULL, 2.8), kind="graph",
        alt="A straight line that falls from 34 kJ at a share of one millionth to zero at a pure substance. Three points lie on it: "
            "carbon dioxide in air at 19.2 kJ, carbon dioxide in the gas of a chimney at 5.3 kJ and oxygen in air at 3.9 kJ.")
def views(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.4, 1.5, 12.6, 6.0), (-6, 0), (0, 40), [], [0, 10, 20, 30, 40], "share of the substance in the store", "least work in kJ for the first mole")
    for k in range(-6, 1):
        c.segment(g(k, 0), g(k, 40), color=tint(GREY, 0.65), width=0.5, layer=BACK)
        words(c, g(k, 0)[0], 1.2, "0.001" if k == -3 else ten(k))
    c.path([g(-6, first(1e-6)), g(0, 0)], color=WATER, width=2.0)
    for x, dx, dy, lines, pos in ((0.000425, 0.25, 0.45, "carbon dioxide in air: 19.2 kJ", "right"), (0.12, 0.0, 1.0, ["the gas of a", "chimney: 5.3 kJ"], "center"), (0.21, -1.6, 0.0, "oxygen in air: 3.9 kJ", "left")):
        p = g(math.log10(x), first(x))
        c.circle(p, 0.1, fill=MOLECULES, color=MOLECULES, layer=MARK)
        if pos == "left":
            c.segment(p, (p[0] + dx, p[1] + dy), color=GREY, width=0.5)
        words(c, p[0] + dx, p[1] + dy, lines, pos=pos, colour=MOLECULES)
    says(c, 13.2, 0.35, "computed")
