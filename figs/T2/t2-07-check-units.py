"""T2, Chapter 7, fig:hxr-check-units. Four exchangers on the curves for equal streams."""

from _t2_07 import COLD, FULL, MARK, STILL, co_flow, counter, figure, graph, page, says, words


@figure("t2-07-check-units", size=(FULL, 2.8), kind="graph",
        alt="Two curves of the share that comes back against the transfer units from 0 to 10. A lies on the upper curve at 3 units, B on the lower curve at 2 units, "
            "C on the upper curve at 9 units and D on the upper curve at 1 unit.")
def views(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.5, 1.5, 10.0, 5.9), (0, 10), (0, 1), [0, 2, 4, 6, 8, 10], [0, 0.25, 0.5, 0.75, 1], "transfer units N", "share that comes back")
    for f, ink in ((counter, COLD), (co_flow, STILL)):
        c.path([g(i / 20, f(i / 20)) for i in range(201)], color=ink, width=2.2)
    for name, n, f in (("A", 3, counter), ("B", 2, co_flow), ("C", 9, counter), ("D", 1, counter)):
        p = g(n, f(n))
        c.circle(p, 0.11, fill="ink", color="ink", width=0.5, layer=MARK)
        words(c, p[0], p[1] + (0.36 if name != "B" else -0.36), name)
    says(c, 13.2, 0.25, "computed")
