"""M1, Chapter 2, fig:gnt-check-line. A line for the check."""

from _m1_02 import CHAIN, FULL, GREY, Graph, figure, page, says


@figure("m1-02-check-read-the-line", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A graph of the limiting viscosity number, up to 400 millilitres per gram, against the number of units, up to 600. A straight line starts at zero and reaches 396 at 600 units.")
def line(c):
    page(c, FULL, 2.6)
    g = Graph(c, (1.3, 1.05, 13.1, 5.75), (0, 600), (0, 400))
    for v in range(50, 600, 50):
        c.segment((g.x(v), g.r[1]), (g.x(v), g.r[3]), color="#E5E7EB", width=0.6)
    for v in range(50, 400, 100):
        c.segment((g.r[0], g.y(v)), (g.r[2], g.y(v)), color="#E5E7EB", width=0.6)
    g.frame(range(0, 401, 100), range(0, 601, 100))
    g.names("number of units $x$", "limiting viscosity number in mL/g")
    g.line([(0, 0), (600, 396)], CHAIN, 1.8)
    says(c, 13.1, 6.1, "computed")
    assert GREY
