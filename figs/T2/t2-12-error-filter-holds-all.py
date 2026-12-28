"""T2, Chapter 12, fig:mbr-error-filter-holds-all. Invented curves of the exit of a bed: the expectation, a substance that is held and one that is not."""

from _t2 import GREY, MOLECULES, WRONG, page, says, words
from _t2_01 import graph
from _t2_12 import SALT, held, rise

from chb.figlib import FULL, figure


@figure("t2-12-error-filter-holds-all", size=(FULL, 2.6), kind="graph",
        alt="Two graphs of the exit against the time. Left, what people expect: a line at zero for all times. Right, what happens: "
            "a substance that is not held comes out almost at once, and a held one stays at zero for a long time and then rises to "
            "the value of the entry.")
def views(c):
    page(c, FULL, 2.6)
    for x, name in ((0.9, "expected"), (7.3, "what the exit shows")):
        g = graph(c, (x, 1.5, x + 5.3, 5.2), (0, 10), (0, 1.15), [], [], "time", "")
        words(c, x + 2.65, 6.1, name)
        words(c, x + 0.15, 5.4, "at the exit", pos="right", colour="mutedtext")
        c.segment(g(0, 1), g(10, 1), color=GREY, width=0.6, dash="dashed")
        if name == "expected":
            c.segment(g(0, 0.02), g(10, 0.02), color=WRONG, width=2.2)
            words(c, *g(5, 0.17), "clean for ever", colour=WRONG)
            words(c, *g(5, 0.87), "value at the entry", colour="mutedtext")
        else:
            c.path([g(0.05 * i, rise(0.05 * i, 0.8, 0.5) if i > 1 else 0) for i in range(201)], color=SALT, width=2.0)
            c.path([g(0.05 * i, rise(0.05 * i, 7, 1.1)) for i in range(201)], color=MOLECULES, width=2.0)
            words(c, *g(1.5, 0.75), "not held", pos="right", colour=SALT)
            words(c, *g(5.9, 0.3), "held", pos="left", colour=MOLECULES)
    says(c, 13.2, 0.35, "invented")
