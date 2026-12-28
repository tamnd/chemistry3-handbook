"""T2, Chapter 10, fig:abx-in-ratios-it-is-straight. The balance of a rich gas in shares and in mole ratios."""

from _t2 import MARK, MOLECULES, STILL, page, words
from _t2_10 import graph

from chb.figlib import FULL, figure

KW = 163.0
Y0, Y1 = 0.02 / 0.98, 0.40 / 0.60
LG = 1.5 * (Y1 - Y0) / (0.40 / KW / (1 - 0.40 / KW))
end = (Y1 - Y0) / LG
assert round(1000 * end, 2) == 1.64


@figure("t2-10-in-ratios-it-is-straight", size=(FULL, 3.2), kind="graph",
        alt="Two graphs of the same tower. On the left, in shares, the balance is a bent line and the agreement is straight. On the "
            "right, in mole ratios, the balance is straight and the agreement is bent.")
def views(c):
    page(c, FULL, 3.2)
    for i, t in enumerate(("in shares", "in mole ratios")):
        x = 1.3 + 6.6 * i
        top = (0.5, 1.0)[i]
        g = graph(c, (x, 1.6, x + 4.7, 6.2), (0, 2.5), (0, top), [0, 1, 2], [[0, 0.2, 0.4], [0, 0.5, 1.0]][i], ("$1000\\,x$", "$1000\\,X$")[i], ("$y$", "$Y$")[i])
        xs = [end * k / 60 for k in range(61)]
        line = [Y0 + LG * v for v in xs]
        c.path([g(1000 * (v / (1 + v) if i == 0 else v), q / (1 + q) if i == 0 else q) for v, q in zip(xs, line, strict=True)], color=STILL, width=2.0)
        xc = [0.0025 * k / 60 for k in range(61)]
        c.path([g(1000 * v, KW * v if i == 0 else KW * v / (1 - KW * v)) for v in xc], color=MOLECULES, width=2.0)
        a, b = (g(0, 0.02), g(1000 * end, 0.4)) if i == 0 else (g(0, Y0), g(1000 * end, Y1))
        for p in (a, b):
            c.circle(p, 0.08, fill=STILL, color=STILL, layer=MARK)
        words(c, x + 2.5, 7.5, t)
        words(c, *(g(0.6, 0.335) if i == 0 else g(0.62, 0.57)), "balance", colour=STILL)
        words(c, *(g(1.95, 0.20) if i == 0 else g(2.0, 0.22)), "agreement", colour=MOLECULES)
