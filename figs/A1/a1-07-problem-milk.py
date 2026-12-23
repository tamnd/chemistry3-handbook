"""A1, Chapter 7, fig:edt-milk. Five readings of a back titration against the volume of milk. Constructed numbers."""

from _a1_07 import ANALYTE, dot, graph, page

from chb.figlib import WIDE, figure

PTS = ((2, 22.0), (4, 19.1), (6, 15.9), (8, 13.0), (10, 10.1))
mx, my = (sum(p[i] for p in PTS) / 5 for i in (0, 1))
B = sum((x - mx) * (y - my) for x, y in PTS) / sum((x - mx) ** 2 for x, _ in PTS)
assert f"{B:.3f}" == "-1.495" and f"{my - B * mx:.2f}" == "24.99"


@figure("a1-07-problem-milk", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Five points on a falling straight line: 22.0 mL with 2 mL of milk, 19.1 with 4, 15.9 with 6, 13.0 with 8 and 10.1 with 10. The line is not drawn.")
def milk(c):
    page(c, WIDE, 2.6)
    f = graph(c, (0, 12), (0, 30), (1.2, 1.1, 10.2, 5.5), range(0, 13, 2), range(0, 31, 5), x="milk in mL", y="magnesium solution in mL")
    for p in PTS:
        dot(c, f(*p), ANALYTE, 0.12)
