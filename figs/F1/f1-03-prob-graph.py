"""F1, Chapter 3, fig:bal-prob-graph. Four amounts with two hidden sums: 2 A -> B and B + C -> D, with invented speeds."""

from _f1_03 import BLUE, GREEN, RED, VIOLET

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

K1, K2, H = 0.0625, 0.5, 0.005
Y = [(4.0, 0.0, 1.5, 0.0)]


def rate(y):
    r, q = K1 * y[0] ** 2, K2 * y[1] * y[2]
    return (-2 * r, r - q, -q, q)


for _ in range(2000):   # the midpoint rule
    y = Y[-1]
    m = rate([a + H / 2 * b for a, b in zip(y, rate(y), strict=True)])
    Y.append(tuple(a + H * b for a, b in zip(y, m, strict=True)))
assert all(abs(a + 2 * b + 2 * d - 4) < 1e-9 and abs(c + d - 1.5) < 1e-9 for a, b, c, d in Y)
AT = {t: Y[round(t / H)] for t in (0, 2, 8)}
assert all(abs(x - y) < 0.03 for x, y in zip(AT[2] + AT[8], (2.0, 0.5, 1.0, 0.5, 0.8, 0.4, 0.3, 1.2), strict=True))   # the values of the solution


@figure("f1-03-prob-graph", size=(FULL, 3.0), kind="graph",
        alt="A graph of four amounts against time from 0 to 10. A falls from 4 to 2.0 at time 2 and 0.8 at time 8. B rises from 0 to 0.5 at time 2 and "
            "is 0.4 at time 8. C falls from 1.5 to 1.0 and 0.3. D rises from 0 to 0.5 and 1.2.")
def prob_graph(c):
    f = pl.Frame(c, (0, 10), (0, 4.2), box=(0, 0, 14.5, 8.4))
    f.axes("time", "amount, mol", "", "", xticks=range(0, 11, 2), yticks=(0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4), over=0.25)
    for t in (2, 8):
        c.segment(f(t, 0), f(t, 4.2), color="ink", width=1.0, dash="dashed")
    for j, (name, col, t, pos) in enumerate((("A", BLUE, 1.0, "above right"), ("B", RED, 9.0, "above"), ("C", GREEN, 1.0, "above right"), ("D", VIOLET, 5.5, "above left"))):
        c.path([f(H * i, Y[i][j]) for i in range(0, 2001, 10)], color=col, width=1.8)
        for u in (0, 2, 8):
            c.circle(f(u, AT[u][j]), 0.11, fill=col, color=col)
        c.text(f(t, Y[round(t / H)][j]), name, pos=pos, gap=4, color=col)
    c.view(-1.3, 16.0, -1.1, 9.2)
