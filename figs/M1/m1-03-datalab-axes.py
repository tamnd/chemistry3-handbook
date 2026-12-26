"""M1, Chapter 3, fig:avg-lab-axes. Empty axes for the climbing curve, with the first three and the last three points."""

from _m1_03 import FULL, GREY, GRID, MASS, ROWS, Graph, figure, page, say

GIVEN = [*ROWS[:3], *ROWS[-3:]]


@figure("m1-03-datalab-axes", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Empty axes on a fine grid: log M from 2.7 to 6.0 at the bottom, and the percentage of the mass below from 0 to 100 at the side. Only the first three points at the left end and the last three at the right end are drawn.")
def axes(c):
    page(c, FULL, 3.4)
    g = Graph(c, (1.1, 1.1, 13.2, 7.7), (2.7, 6.0), (0, 100))
    for k in range(34):
        v = 2.7 + 0.1 * k
        c.segment((g.x(v), g.r[1]), (g.x(v), g.r[3]), color="#D3D7DE" if abs(v - round(v * 2) / 2) < 1e-6 else GRID, width=0.7)
    for v in range(0, 101, 5):
        c.segment((g.r[0], g.y(v)), (g.r[2], g.y(v)), color="#D3D7DE" if v % 20 == 0 else GRID, width=0.7)
    g.frame(range(0, 101, 20), [(3.0, "3.0"), (3.5, "3.5"), (4.0, "4.0"), (4.5, "4.5"), (5.0, "5.0"), (5.5, "5.5"), (6.0, "6.0")], grid=False)
    g.names(r"log M")
    say(c, g.r[0] - 0.1, 8.05, "percent of the mass in shorter chains", pos="right", color=GREY)
    for a, b in GIVEN:
        c.circle((g.x(a), g.y(b)), 0.085, n=18, color=MASS, fill=MASS, width=0.5)
    assert len(GIVEN) == 6
