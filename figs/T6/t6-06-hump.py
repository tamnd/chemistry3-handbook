"""T6, Chapter 6, fig:rwy-hump. The hump of theta times e to the minus theta, with its top at one step."""

from _t6 import MADE, MARK, REMOVED, curve, mark, page, plot, says, words
from _t6_06 import EDGE, high, hoop, hump, low, same

from chb.figlib import FULL, figure


@figure("t6-06-hump", size=(FULL, 3.0), kind="graph",
        alt="A graph of theta times e to the minus theta against theta, the rise in steps, from 0 to 4. The curve climbs steeply "
            "from zero, has its top of 0.368 at 1 step, and falls slowly. A level line at 0.25 meets it twice, at 0.36 and at 2.15 "
            "steps. A dashed level line at 0.45 passes above the top.")
def views(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.6, 1.6, 9.2, 6.2), (0, 4), (0, 0.5), (0, 1, 2, 3, 4), (0, 0.1, 0.2, 0.3, 0.4, 0.5), "rise of the temperature, in steps", "heat made against cooling", ytick=lambda v: f"{v:g}")
    curve(c, at, hump, 0, 4, colour=MADE, width=2.4)
    mark(c, *at(1, EDGE))
    same(EDGE, 0.368, 3)
    p, q = low(0.25), high(0.25)
    same(p, 0.36, 2)
    same(q, 2.15, 2)
    c.path([at(0, 0.25), at(4, 0.25)], color=REMOVED, width=1.4)
    c.path([at(0, 0.45), at(4, 0.45)], color=REMOVED, width=1.4, dash="dashed")
    hoop(c, at(p, 0.25))
    c.circle(at(q, 0.25), 0.13, color="ink", width=1.2, dash="dashed", layer=MARK)
    words(c, at(1, 0)[0], at(0, EDGE)[1] + 0.33, "0.368", pos="center")
    words(c, 9.7, at(0, 0.45)[1], "above the top: lost", pos="right", gap=0)
    words(c, 9.7, at(0, 0.25)[1], ["below it: two states,", "the left one lasts"], pos="right", gap=0)
    says(c, 13.2, 0.35, "computed, one curve for all mixtures and vessels")
