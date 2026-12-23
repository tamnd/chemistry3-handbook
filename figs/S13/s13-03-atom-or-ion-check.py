"""S13, Chapter 3, fig:zed-atom-or-ion. Four particles: which of them are ions?"""

from _s13 import page
from _s13_03 import atom

from chb.figlib import FULL, figure


@figure("s13-03-atom-or-ion-check", size=(FULL, 1.6), kind="particles",
        alt=("Four particles in a row. The first has 5 plus and 5 electrons. The second has 9 plus and 10 electrons. The third has 4 "
             "plus and 2 electrons. The fourth has 7 plus and 7 electrons."))
def check(c):
    page(c, FULL, 1.6)
    for k, (z, rings) in enumerate(((5, (2, 3)), (9, (2, 8)), (4, (2,)), (7, (2, 5)))):
        x = 1.7 + 3.35 * k
        atom(c, x, 2.4, z, rings, first=0.7, step=0.6, r=0.13, nucleus=0.38)
        c.text((x, 0.45), str(k + 1), pos="center", color="mutedtext")
