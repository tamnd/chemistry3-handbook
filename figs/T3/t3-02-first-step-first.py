"""T3, Chapter 2, fig:hzx-first-step-first. The hours for a change once and for guarding each day."""

from _t3 import GONE, MASS, page, says, words
from _t3_02 import graph
from chb.figlib import FULL, figure


@figure("t3-02-first-step-first", size=(FULL, 2.9), kind="graph",
        alt="A graph over 15 years with hours of work upwards. A level line at 1000 hours is the change of the substance, done "
            "once. A straight line from zero grows by 110 hours a year and ends at 1650. They meet at 9.1 years.")
def views(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.6, 1.35, 9.6, 6.0), (0, 15), (0, 2000), range(0, 16, 3), range(0, 2001, 500), "years", "hours of work, added up", yticklabels=["0", "500", "1000", "1500", "2000"])
    f.curve(((0, 15), (1000, 1000)), color=MASS, width=1.6)
    f.curve(((0, 15), (0, 1650)), color=GONE, width=1.6)
    f.point(1000 / 110, 1000, color="ink", r=3.0)
    words(c, *f(1000 / 110 + 0.1, 620), "9.1 years", pos="right")
    c.arrow(f(1000 / 110 + 0.9, 720), f(1000 / 110 + 0.12, 940), color="ink", width=0.8)
    words(c, *f(15.4, 1000), ["change it once:", "1000 hours"], pos="right", colour=MASS)
    words(c, *f(15.4, 1650), ["guard it each day:", "110 hours a year"], pos="right", colour=GONE)
    says(c, 13.2, 0.45, "our numbers")
