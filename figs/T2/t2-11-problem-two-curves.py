"""T2, Chapter 11, fig:scd-problem-two-curves. Two solids K and M, each as a slab of 1 cm and of 2 cm. The curves are computed with invented
numbers."""

from _t2 import GREY, STILL, WATER, page, says, words
from _t2_01 import graph
from _t2_11 import Drying, slab_mean
from chb.figlib import FULL, figure


@figure("t2-11-problem-two-curves", size=(FULL, 3.1), kind="graph",
        alt="Two graphs of the share of water against the time. For K the thin slab has lost half after 2 hours and the thick one "
            "after 4 hours. For M it is 2 hours and 8 hours.")
def views(c):
    page(c, FULL, 3.1)
    fo = 0.3934
    assert abs(slab_mean(fo, 1e6, 200) - 0.5) < 0.001
    for x0, name, thin, thick in ((1.4, "solid K", Drying(1, 0.25, 0, 4).water, Drying(1, 0.25, 0, 8).water),
                                  (8.1, "solid M", lambda t: slab_mean(max(t, 1e-3) * fo / 2, 1e6, 40), lambda t: slab_mean(max(t, 1e-3) * fo / 8, 1e6, 40))):
        g = graph(c, (x0, 1.7, x0 + 4.9, 6.3), (0, 12), (0, 1.05), [0, 2, 4, 6, 8, 10, 12], [0, 0.25, 0.5, 0.75, 1], "time in h", "share of the water")
        c.segment(g(0, 0.5), g(12, 0.5), color=GREY, width=0.8, dash="dashed")
        words(c, x0 + 3.0, 7.1, name)
        c.path([g(0, 1)] + [g(t / 5, thin(t / 5)) for t in range(1, 61)], color=STILL, width=1.8)
        c.path([g(0, 1)] + [g(t / 5, thick(t / 5)) for t in range(1, 61)], color=WATER, width=1.8)
        words(c, *g(5.3 if name[-1] == "K" else 7.0, 0.76 if name[-1] == "M" else 0.66), "2 cm", colour=WATER, pos="right")
        words(c, *g(0.35, 0.2), "1 cm", colour=STILL, pos="right")
    says(c, 13.2, 0.3, "computed for invented solids")
