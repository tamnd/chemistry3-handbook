"""T6, Chapter 6, fig:rwy-distance-to-the-edge. The rise against the Semenov number: flat at first and steep at the edge."""

from _t6 import GREY, MADE, mark, page, plot, rect, says, words
from _t6_06 import EDGE, PALE, hump, low, same

from chb.figlib import FULL, figure


@figure("t6-06-distance-to-the-edge", size=(FULL, 3.0), kind="graph",
        alt="A graph of the rise in steps against the Semenov number from 0 to 0.4. The curve starts at zero, stays nearly straight "
            "up to 0.2, and then turns up. At 0.10 the rise is 0.11 steps, at 0.20 it is 0.26, at 0.30 it is 0.49, at 0.36 it is "
            "0.81 and at 0.368 the curve ends at 1 step with an upright tangent. Beyond the end is a grey zone.")
def views(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.6, 1.6, 9.2, 6.2), (0, 0.45), (0, 1.2), (0, 0.1, 0.2, 0.3, 0.4), (0, 0.25, 0.5, 0.75, 1), "Semenov number", "rise, in steps", tick=lambda v: f"{v:g}", ytick=lambda v: f"{v:g}")
    a, b = at(EDGE, 0), at(0.45, 1.2)
    rect(c, a[0], a[1], b[0], b[1], colour=None, width=0, fill=PALE)
    c.path([at(hump(i / 200), i / 200) for i in range(201)], color=MADE, width=2.4)
    c.path([a, (a[0], b[1])], color=GREY, width=1.0, dash="dashed")
    for v, r in ((0.1, 0.11), (0.2, 0.26), (0.3, 0.49), (0.36, 0.81)):
        same(low(v), r, 2)
        mark(c, *at(v, low(v)))
        words(c, at(v, 0)[0] - 0.14, at(0, low(v))[1] + 0.24, f"{r}", pos="left")
    words(c, at(0.409, 0)[0], at(0, 0.6)[1], "no state", colour="mutedtext")
    words(c, 9.7, 5.0, ["The last step to", "the right is the", "smallest, and it", "brings the most."], pos="right", gap=0)
    says(c, 13.2, 0.35, "computed, one step is 9.4 K for the mixture of the chapter")
