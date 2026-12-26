"""P6, Chapter 11, fig:rdf-check-read. The invented curve of an unknown liquid."""

from _p6_11 import FACTOR, MODEL, NARROW, graph, one, page, through, top

from chb.figlib import figure


@figure("p6-11-check-read-g", size=(NARROW, 2.4), kind="graph",
        alt="A curve against the distance from 0 to 1.6 nanometres. It is zero up to 0.45, has a peak of 2.7 at 0.51, a "
            "valley at 0.73 and a low hill at about 0.97.")
def fig(c):
    page(c, NARROW, 2.4)
    f = graph(c, (1.1, 1.3, 11.3, 5.0), (0, 1.6), (0, 3.2), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6), (0, 1, 2, 3), "distance $r$ / nm", "$g(r)$")
    one(c, f, "")
    g = [(1.35 * x, v) for x, v in MODEL["liquid-110"]]
    print("peak", top(g, 0.4, 0.6), "valley", top(g, 0.6, 0.9, True), "second", top(g, 0.85, 1.1), "begins", [x for x, v in g if v > 0.05][0])
    through(c, f, g, color=FACTOR)
