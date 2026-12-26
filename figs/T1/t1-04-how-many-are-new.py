"""T1, Chapter 4, Section 5. fig:rxb-how-many-are-new. The table of the atoms and the count."""

from _t1 import MASS, page, words
from _t1_04 import GREEN, TEX

import numpy as np

from chb.figlib import FULL, figure
from chb.figlib.particles import atoms_of
from chb.figlib.table import Table

H = 2.2
SUBS, ELEMENTS = ("CH4", "H2O", "CO", "CO2", "H2"), ("C", "H", "O")
A = [[atoms_of(s).get(e, 0) for s in SUBS] for e in ELEMENTS]
N, R = len(SUBS), int(np.linalg.matrix_rank(np.array(A)))
assert (N, R) == (5, 3)


@figure("t1-04-how-many-are-new", size=(FULL, H), kind="drawing",
        alt="A table with five columns, one for each substance, and three rows, one for each kind of atom. A brace above counts five substances, a brace on the side counts three rows that say something new. Beside it stands 5 minus 3 is 2.")
def way(c):
    page(c, FULL, H)
    t = Table(c, [[str(v) for v in row] for row in A], head=[TEX[s] for s in SUBS], left=list(ELEMENTS), at=(1.2, 4.2), height=0.72,
              widths=[1.05] * 5)
    c.brace((t.x[0] + 0.05, 4.35), (t.x[-1] - 0.05, 4.35), color=MASS)
    words(c, (t.x[0] + t.x[-1]) / 2, 5.05, "5 substances", colour=MASS)
    c.brace((t.x[-1] + 0.15, t.y(0) + 0.3), (t.x[-1] + 0.15, t.y(2) - 0.3), color=GREEN)
    words(c, t.x[-1] + 0.6, t.y(1), ["3 rows, each", "says something", "new"], pos="right", colour=GREEN)
    words(c, 11.7, 3.3, "$5-3=2$", size="large")
    words(c, 11.7, 2.4, "new reactions")
