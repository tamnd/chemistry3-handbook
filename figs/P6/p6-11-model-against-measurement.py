"""P6, Chapter 11, fig:rdf-model-test. The model of argon at 85 K and the measured curve."""

from _p6_11 import ARGON, FACTOR, FULL, MODEL, graph, measured, one, page, through, words

from chb.figlib import figure


@figure("p6-11-model-against-measurement", size=(FULL, 2.9), kind="graph",
        alt="A line and filled dots against the distance from 0.2 to 1.3 nanometres. They go together over all hills. The "
            "line stands a little to the right of the dots at the first peak, and its later hills are also a little farther "
            "out.")
def fig(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.1, 1.35, 11.4, 6.5), (0.2, 1.3), (0, 3.5), (0.2, 0.4, 0.6, 0.8, 1.0, 1.2), (0, 1, 2, 3), "distance $r$ / nm", "$g(r)$")
    one(c, f)
    through(c, f, MODEL["liquid-85"], color=FACTOR, width=1.6)
    measured(c, [f(x, v) for x, v in ARGON[::4] if 0.3 <= x <= 1.3], r=0.055)
    c.segment((7.6, 5.9), (8.4, 5.9), color=FACTOR, width=1.6)
    words(c, 8.6, 5.9, "model, simulated", pos="right")
    measured(c, [(8.0, 5.35)], r=0.07)
    words(c, 8.6, 5.35, "measured", pos="right")
