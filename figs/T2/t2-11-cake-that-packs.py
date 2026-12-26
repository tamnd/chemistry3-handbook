"""T2, Chapter 11, fig:scd-cake-that-packs. The speed of two cakes against the pressure difference, compared with 20 kPa, from the two
measured laws of mahdi2019."""

from _t2 import GREY, STILL, WATER, page, says, words
from _t2_01 import graph
from chb.figlib import FULL, figure


@figure("t2-11-cake-that-packs", size=(FULL, 3.0), kind="graph",
        alt="Three lines that start at the same point. The dashed one climbs straight. The one for calcium carbonate stays a little"
            " under it. The one for talc stays far under it.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.6, 1.4, 9.3, 6.4), (20, 72), (0.8, 3.7), [20, 30, 40, 50, 60, 70], [1, 2, 3], "pressure difference in kPa", "speed, compared with 20 kPa")
    ends = ((0, GREY, ["a cake that does", "not give way"], "dashed", 1.2), (0.19, WATER, ["calcium carbonate"], "solid", 2.0), (0.47, STILL, ["talc"], "solid", 2.0))
    for n, ink, name, dash, w in ends:
        c.path([g(p, (p / 20) ** (1 - n)) for p in range(20, 71)], color=ink, width=w, dash=dash)
        words(c, 9.5, g(0, 3.5 ** (1 - n))[1] + (0.25 if n == 0 else 0), name, pos="right", colour=ink)
    assert round(2**0.81, 2) == 1.75 and round(2**0.53, 2) == 1.44
    says(c, 13.2, 0.3, "computed from two measured laws")
