"""B3, Chapter 4, fig:rpl-fork. A fork that moves to the right, with both lanes, the wedge at the fork, a polymerase with its ring at each growing end, and three pieces with their primers."""

from _b3 import RNA, page, tint
from _b3_01 import words
from _b3_04 import HELICASE, HOLD, NEW, OLD, fork
from _b3_strand import end
from chb.figlib import FULL, figure


def machine(c, x, y):
    """A polymerase with its ring at the growing end (x, y); it is drawn below the strands."""
    c.rounded_rect(x - 0.55, y - 0.52, x + 0.55, y + 0.52, 0.3, fill=tint(HOLD, 0.72), color=HOLD, width=1.0)


@figure("b3-04-fork", size=(FULL, 2.7), aspect="auto", kind="mechanism",
        alt="A fork that opens towards the right. On the upper lane one long new strand has its arrow head at the right, close behind the fork. On the lower lane three pieces have their heads at the left, and each has a short purple primer at its right end.")
def the_fork(c):
    page(c, FULL, 2.7)
    y, up, gap = 3.75, 1.55, 0.55
    machine(c, 8.4, y + up - gap / 2)
    machine(c, 6.75, y - up + gap / 2)
    fork(c, 0.9, 12.9, y, up, up, 10.05, 0.6, gap, pieces=((8.45, 6.35), (5.95, 3.55), (3.15, 1.0)), slope=1.3)
    c.polygon([(9.7, y + 0.62), (9.7, y - 0.62), (10.4, y)], fill=HELICASE, color="#78350F", width=0.8)
    c.arrow((10.9, y + 0.75), (12.5, y + 0.75), color="ink", width=1.6)
    words(c, 11.7, y + 1.1, "the fork moves")
    words(c, 10.15, y - 0.8, "helicase", "right", HELICASE)
    words(c, 4.2, y + up + 0.4, "leading strand: without a break")
    words(c, 4.2, y - up - 0.4, "lagging strand: in pieces")
    words(c, 8.4, y + up + 0.45, "polymerase", colour=HOLD)
    v = y - up + gap
    end(c, 0.85, y + up - gap, "5", "left")
    end(c, 8.8, y + up - gap - 0.36, "3", "right")
    end(c, 8.5, v - 0.02, "5", "right")
    end(c, 5.95, v + 0.42, "5", "left")
    end(c, 3.55, v + 0.42, "3", "right")
    for x, ink, t in ((1.2, OLD, "old"), (3.3, NEW, "new DNA"), (6.1, RNA, "primer of RNA")):
        c.segment((x, 0.4), (x + 0.6, 0.4), color=ink, width=4.5)
        words(c, x + 0.75, 0.4, t, "right")
