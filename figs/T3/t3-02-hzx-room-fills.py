"""T3, Chapter 2, fig:hzx-room-fills. A room with a leak of 1 g an hour, with one and with two changes of air."""

import math

from _t3 import GONE, GREY, MASS, WRONG, page, says, words
from _t3_02 import conc, graph
from chb.figlib import FULL, figure


@figure("t3-02-hzx-room-fills", size=(FULL, 3.0), kind="graph",
        alt="Two curves over eight hours, both from zero. With two changes of air an hour the vapour climbs to 10 milligrams in a "
            "cubic metre, with one change to 20. Rings mark 90 percent of the final value, at 1.2 and at 2.3 hours. A broken line "
            "at 25 is the limit.")
def views(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.3, 1.35, 11.0, 6.3), (0, 8), (0, 30), range(9), range(0, 31, 10), "hours since the start of the shift", "milligrams in a cubic metre")
    f.curve(((0, 8), (25, 25)), color=WRONG, dash="dashed", width=1.2)
    words(c, *f(0.2, 27), "the limit", pos="right", colour=WRONG)
    for n, ink, dash in ((1, GONE, "solid"), (2, MASS, "solid")):
        f.curve(lambda t, n=n: conc(t, change=n), 0, 8, color=ink, dash=dash, width=1.6)
        t9 = math.log(10) / n
        f.point(t9, conc(t9, change=n), color=ink, r=3.0, hollow=True)
        p = f(8, conc(8, change=n))
        words(c, p[0] + 0.15, p[1], ["one change", "an hour"] if n == 1 else ["two changes", "an hour"], pos="right", colour=ink)
    words(c, *f(2.75, 15.8), "90 percent", pos="right", colour=GREY)
    c.arrow(f(2.7, 16.0), f(2.42, 17.4), color=GREY, width=0.8)
    c.arrow(f(2.7, 15.2), f(1.3, 9.6), color=GREY, width=0.8)
    says(c, 13.2, 0.4, "computed")
