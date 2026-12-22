"""F1, Chapter 3, fig:bal-enzyme-totals. Four concentrations of an enzyme reaction with invented rate constants, and the two sums that stay."""

from _f1_03 import BLUE, GREEN, RED, VIOLET

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

K_ON, K_OFF, K_CAT = 1.0, 0.5, 0.8   # invented, in units of the total enzyme and of one time unit
H = 0.01


def rate(y):
    e, s, es, _ = y
    on, off, cat = K_ON * e * s, K_OFF * es, K_CAT * es
    return (-on + off + cat, -on + off, on - off - cat, cat)


Y = [(1.0, 3.0, 0.0, 0.0)]
for _ in range(900):   # Runge and Kutta, fourth order
    y = Y[-1]
    k1 = rate(y)
    k2 = rate([a + H / 2 * b for a, b in zip(y, k1, strict=True)])
    k3 = rate([a + H / 2 * b for a, b in zip(y, k2, strict=True)])
    k4 = rate([a + H * b for a, b in zip(y, k3, strict=True)])
    Y.append(tuple(a + H / 6 * (p + 2 * q + 2 * r + t) for a, p, q, r, t in zip(y, k1, k2, k3, k4, strict=True)))
assert 0.55 < max(y[2] for y in Y) < 0.7
assert all(abs(e + es - 1) < 1e-9 and abs(s + es + p - 3) < 1e-9 for e, s, es, p in Y)


@figure("f1-03-enzyme-totals", size=(FULL, 2.8), kind="graph",
        alt="A graph of four concentrations against time. S falls from 3 to near 0, and P climbs from 0 to near 3. E falls fast from 1, stays low and "
            "comes back. ES climbs fast to about 0.6 and falls again. Two dashed level lines: S + ES + P at 3 and E + ES at 1.")
def enzyme_totals(c):
    f = pl.Frame(c, (0, 9), (0, 3.4), box=(0, 0, 14.5, 7.6))
    f.axes("time", "concentration", "", "", xticks=(0, 3, 6, 9), yticks=range(0, 4), over=0.25)
    for j, col in ((0, BLUE), (1, RED), (2, VIOLET), (3, GREEN)):
        c.path([f(H * i, Y[i][j]) for i in range(0, 901, 10)], color=col, width=1.8)
    for v in (3, 1):
        c.segment(f(0, v), f(9, v), color="ink", width=1.2, dash="dashed")
    c.text(f(9, 3), "S + ES + P", pos="right", gap=6)
    c.text(f(9, 1), "E + ES", pos="right", gap=6)
    c.text(f(1.4, Y[140][1]), "S", pos="above right", gap=4, color=RED)
    c.text(f(4.6, Y[460][3]), "P", pos="above left", gap=4, color=GREEN)
    c.text(f(0.9, Y[90][2]), "ES", pos="above", gap=4, color=VIOLET)
    c.text(f(1.2, Y[120][0]), "E", pos="below", gap=3, color=BLUE)
    c.view(-1.3, 18.2, -1.1, 8.4)
