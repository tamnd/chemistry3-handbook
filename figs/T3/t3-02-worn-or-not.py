"""T3, Chapter 2, fig:hzx-worn-or-not. The mean exposure against the share of days with the glove on."""

from _t3 import GONE, MASS, page, says, words
from _t3_02 import graph
from chb.figlib import FULL, figure


@figure("t3-02-worn-or-not", size=(FULL, 3.0), kind="graph",
        alt="A graph with the share of days with a glove from 0 to 100 percent to the right and the mean exposure from 0 to 100 "
            "percent of that with bare hands upwards. Two lines fall from 100 percent. One glove lets a tenth through and ends at "
            "10 percent. The other lets a thousandth through and ends close to 0. A ring at 95 percent of the days marks 5.1 "
            "percent on the lower line.")
def views(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.4, 1.35, 9.6, 6.3), (0, 100), (0, 100), range(0, 101, 20), range(0, 101, 20), "days with the glove on, percent", "mean exposure, percent of bare hands")
    for g, ink in ((0.1, GONE), (0.001, MASS)):
        f.curve(lambda x, g=g: 100 * (1 - x / 100 + g * x / 100), 0, 100, color=ink, width=1.6)
    f.point(95, 100 * (0.05 + 0.95 * 0.001), color=MASS, r=3.2, hollow=True)
    words(c, *f(103, 15), ["glove that lets", "a tenth through"], pos="right", colour=GONE)
    words(c, *f(103, -3.5), ["glove that lets", "a thousandth through"], pos="right", colour=MASS)
    words(c, *f(60, 76), ["on five of 100 days forgotten:", "5.1 percent"], pos="right")
    c.arrow(f(84, 64), f(94.5, 9), color="ink", width=0.8)
    says(c, 13.2, 6.7, "computed")
