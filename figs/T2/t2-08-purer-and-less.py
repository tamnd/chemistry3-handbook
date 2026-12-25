"""T2, Chapter 8, fig:eqs-purer-and-less. The purity and the amount of the vapour behind each pot."""

from _t2 import MOLECULES, WATER
from _t2_08 import CHAIN, dot, graph, page, words

from chb.figlib import FULL, figure


@figure("t2-08-purer-and-less", size=(FULL, 2.95), kind="graph",
        alt="Two graphs over the number of the pot from 0 to 6. In the left one the mole fraction of A climbs from 0.5 to 0.955. In "
            "the right one the amount falls from 100 mol to 1.6 mol, a half each time.")
def views(c):
    page(c, FULL, 2.95)
    n = list(range(7))
    g = graph(c, (1.4, 1.4, 6.0, 5.8), (0, 6), (0, 1), n, [0, 0.5, 1], "number of the pot", "share of A in the vapour")
    f = graph(c, (8.2, 1.4, 12.8, 5.8), (0, 6), (0, 105), n, [0, 25, 50, 75, 100], "number of the pot", "amount in mol")
    pure = [0.5, *[y for _, y, _ in CHAIN]]
    much = [100, *[m for _, _, m in CHAIN]]
    for q, v, k in ((g, pure, MOLECULES), (f, much, WATER)):
        c.path([q(i, p) for i, p in enumerate(v)], color=k, width=1.4)
        for i, p in enumerate(v):
            dot(c, q(i, p), colour=k)
    words(c, *g(5.9, 0.8), "0.955", pos="left")
    words(c, *f(5.9, 12), "1.6 mol", pos="left")
