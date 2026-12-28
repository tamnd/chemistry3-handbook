"""T3, Chapter 2, fig:hzx-vapour-against-limit. The map of the liquids with lines of equal quotient."""

from _t3 import GONE, MASS, page, words
from _t3_02 import liquid_map, same_quotient
from chb.figlib import FULL, figure


@figure("t3-02-vapour-against-limit", size=(FULL, 3.4), kind="graph",
        alt="A map with the limit from 1 to 10,000 parts in a million to the right and the vapour pressure from 0.01 to 1000 "
            "millibars upwards, both with steps of ten. Four straight parallel lines rise from left to right. They are the "
            "quotients 1, 10, 100 and 1000 over the liquid. Two arrows on one of them show one step to the right and one step up. "
            "The upper left corner has the words much vapour, strict limit. The lower right corner has little vapour, mild limit.")
def views(c):
    page(c, FULL, 3.4)
    f = liquid_map(c, (1.6, 1.4, 10.4, 7.4))
    for q in (1, 10, 100, 1000):
        e = same_quotient(c, f, q, GONE, width=1.3)
        top = e[1] > 7.3
        words(c, e[0] + (0 if top else 0.15), e[1] + (0.3 if top else 0), f"HQ = {q}", pos="center" if top else "right", colour=GONE)
    a, b, d = f(2, -1), f(3, -1), f(3, 0)
    c.arrow(a, b, color=MASS, width=1.5)
    c.arrow(b, d, color=MASS, width=1.5)
    words(c, (a[0] + b[0]) / 2, a[1] - 0.3, "milder", colour=MASS)
    words(c, b[0] + 0.15, (b[1] + d[1]) / 2, "more vapour", pos="right", colour=MASS)
    words(c, *f(0.1, 2.5), ["worst place:", "strict limit,", "much vapour"], pos="right")
    words(c, *f(3.95, -1.5), ["best place:", "mild limit,", "little vapour"], pos="left")
