"""M1, Chapter 9, fig:cop-check-pattern. The question of the check: what do the two ratios of this chain look like?"""

from _m1_09 import beads, key, page
from chb.figlib import FULL, figure


@figure("m1-09-check-pattern", size=(FULL, 1.6), aspect="auto", kind="particles",
        alt="A chain of twenty-four units. After a full bead there is nearly always an open one and after an open bead nearly always a full one. Two full beads are neighbours at one place, two open beads at another.")
def check_pattern(c):
    page(c, FULL, 1.6)
    beads(c, 2.4, 2.4, "abababaababababbabababab", step=0.38, r=0.13)
    key(c, 2.4, 1.0)
