"""O2, Chapter 4, fig:gri-opening. Two beakers of pentan-2-ol and two cuts of the same molecule."""

import math

import numpy as np
from _o2 import IN, OUT, page, tint
from _o2_04 import band, cut, say, sk

from chb.figlib import FULL, figure

H = 2.75


@figure("o2-04-opening-two-dotted-lines", size=(FULL, H), kind="drawing",
        alt="Two equal beakers with a clear liquid stand on one table. Over each beaker stands the skeleton of pentan-2-ol. On the left a dotted line cuts the bond "
            "between the carbon atom with OH and the methyl group at the end. On the right it cuts the bond to the chain of three carbon atoms. The pieces "
            "have two pale colours. Under the beakers stand the words: 4 and 1 carbon atoms, 2 and 3 carbon atoms.")
def opening(c):
    page(c, FULL, H)
    c.polygon([(0.2, 0.75), (13.2, 0.75), (13.2, 0.95), (0.2, 0.95)], color=None, fill=tint("#8B5E34", 0.45))
    for x, small, big, bond, words in ((3.4, (5,), (1, 2, 3, 4, 6), (4, 5), "4 carbon atoms and 1"), (10.0, (1, 2, 3), (4, 5, 6), (4, 3), "2 carbon atoms and 3")):
        d = sk(c, "pentan-2-ol", x, 5.35, 0.98)
        band(c, d, big, OUT, 0.3)
        band(c, d, small, IN, 0.3)
        cut(c, d, *bond, long=0.62, colour="ink")
        low = [(x + 0.95 * math.cos(a), 1.1 + 0.13 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 30)]
        c.path([(x - 0.95, 2.3), *low, (x + 0.95, 2.3)], closed=True, color=None, fill=tint("#7AA2D6", 0.75))
        c.path([(x + 0.95 * math.cos(a), 2.3 + 0.12 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40)], closed=True, color="#7AA2D6", width=0.8, fill=tint("#7AA2D6", 0.85))
        rim = [(x + 0.95 * math.cos(a), 3.4 + 0.14 * math.sin(a)) for a in np.linspace(-math.pi + 0.45, math.pi - 0.45, 40)]
        c.path([(x - 0.95, 3.2), *low, (x + 0.95, 3.4)], color="ink", width=1.2)
        c.path([(x - 0.95, 3.2), (x - 0.97, 3.32), (x - 1.2, 3.47), rim[0], *rim[1:], (x - 1.2, 3.47)], color="ink", width=1.1)      # the rim, with the spout on the left
        for y in (1.6, 1.95, 2.65, 3.0):
            c.segment((x + 0.62, y), (x + 0.86, y), color="#9AA1AB", width=0.8)
        say(c, x, 0.4, words)
