"""B3, Chapter 4, fig:rpl-check-ends. A fork that moves to the left, with four ends to name: a 3', b 3', c 5', d 5'. The lower lane is the lagging one."""

from _b3 import page
from _b3_01 import words
from _b3_04 import fork
from _b3_strand import end
from chb.figlib import FULL, figure


@figure("b3-04-check-the-ends-of-a-fork", size=(FULL, 1.75), aspect="auto", kind="mechanism",
        alt="A fork that opens towards the left. The right end of the upper old strand is called a, the left end of the long upper new strand b, the left end of the lower new piece near the fork c, and the right end of the lower old strand d. Only the two ends of the closed helix at the left are marked.")
def check_ends(c):
    page(c, FULL, 1.75)
    y = 2.2
    fork(c, 12.6, 0.95, y, 1.3, 1.3, 3.6, 0.6, 0.55, pieces=((5.4, 8.3), (8.8, 12.0)), marks=False, heads=False, slope=1.2)
    end(c, 0.9, y + 0.22, "5", "left")
    end(c, 0.9, y - 0.22, "3", "left")
    c.arrow((2.7, y + 0.8), (1.2, y + 0.8), color="ink", width=1.6)
    words(c, 1.95, y + 1.15, "the fork moves")
    for x, v, t in ((12.95, y + 1.3, "a"), (5.05, y + 0.72, "b"), (5.05, y - 0.72, "c"), (12.95, y - 1.3, "d")):
        c.circle((x, v), 0.24, fill="white", color="#BE123C", width=1.2)
        words(c, x, v, t)
