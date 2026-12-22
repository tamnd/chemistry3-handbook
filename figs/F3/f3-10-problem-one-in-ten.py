"""F3, Chapter 10, fig:odd-problem-one-in-ten. Twenty honest readings, and the same without the two farthest."""

from _f3_10 import FAR, READ, near, stdev

from chb.figlib import FULL, figure

HALF = (0.06, 0.19, 0.32, 0.45, 0.60, 0.76, 0.93, 1.15, 1.44, 1.96)          # the middles of twenty equal shares of the bell
READINGS = sorted(50 + s * h for h in HALF for s in (-1, 1))
KEPT = READINGS[1:-1]


@figure("f3-10-problem-one-in-ten", size=(FULL, 1.6), kind="graph",
        alt="Two rows of dots over a line from 48 to 52 milligrams per litre. The upper row has twenty dots, close together near 50 and wider "
            "apart outside. In the lower row the first dot, at 48.04, and the last, at 51.96, are only empty rings with a stroke.")
def one_in_ten(c):
    assert len(READINGS) == 20 and near(stdev(READINGS), 0.99, 2) and near(stdev(KEPT), 0.81, 2) and near(READINGS[-1], 51.96, 6)

    def x(v):
        return 2.6 * (v - 50)
    for row, words in enumerate(("as measured", "as reported")):
        y = 1.0 - 1.0 * row
        for v in READINGS:
            gone = row == 1 and v not in KEPT
            c.point((x(v), y), color=FAR if gone else READ, hollow=gone, r=2.8)
            if gone:
                c.segment((x(v) - 0.2, y - 0.2), (x(v) + 0.2, y + 0.2), color=FAR, width=0.9)
        c.text((x(50), y + 0.42), words, pos="center", gap=0)
    c.segment((x(47.8), -0.55), (x(52.2), -0.55), width=0.6)
    for t in range(48, 53):
        c.tick((x(t), -0.55))
        c.label((x(t), -0.55), str(t), pos="below", size="footnotesize", tick=True)
    c.text((x(50), -1.45), "concentration, in mg/L", pos="center", gap=0)
