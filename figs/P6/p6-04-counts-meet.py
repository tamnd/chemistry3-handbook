"""P6, Chapter 4, fig:mon-counts-meet. The two true counts of three beads, divided by the simple one."""

from _p6_04 import FULL, GREY, MANY, SMALL, WAY, graph, log10, page, words

from chb.figlib import figure


@figure("p6-04-counts-meet", size=(FULL, 2.6), kind="graph",
        alt="The number of boxes from 10 to 1000 on a scale of powers. The count with any number of beads in a box begins at "
            "1.32 times the simple count and falls to one. The count with at most one begins at 0.72 and climbs to one. At "
            "100 boxes they stand at 1.03 and 0.97.")
def f(c):
    page(c, FULL, 2.6)
    def more(m):
        return (m + 1) * (m + 2) / m**2
    def less(m):
        return (m - 1) * (m - 2) / m**2
    assert [round(v, 2) for v in (more(10), less(10), more(100), less(100))] == [1.32, 0.72, 1.03, 0.97]
    marks = (10, 30, 100, 300, 1000)
    f = graph(c, (1.5, 1.35, 9.2, 5.4), (1, 3), (0.6, 1.4), [log10(m) for m in marks], (0.6, 0.8, 1.0, 1.2, 1.4), "number of boxes",
              "true count / simple count", xticklabels=[str(m) for m in marks])
    c.segment(f(1, 1), f(3, 1), color=GREY, width=1.0, dash="dashed")
    f.curve(lambda x: more(10**x), 1, 3, color=MANY, width=1.7)
    f.curve(lambda x: less(10**x), 1, 3, color=WAY, width=1.7, dash="dashed")
    c.segment((9.7, 4.5), (10.4, 4.5), color=MANY, width=1.7)
    words(c, 10.55, 4.5, "any number", pos="right", color=MANY, size=SMALL)
    words(c, 10.55, 4.08, "in a box", pos="right", color=MANY, size=SMALL)
    c.segment((9.7, 2.5), (10.4, 2.5), color=WAY, width=1.7, dash="dashed")
    words(c, 10.55, 2.5, "at most one", pos="right", color=WAY, size=SMALL)
    words(c, 10.55, 2.08, "in a box", pos="right", color=WAY, size=SMALL)
