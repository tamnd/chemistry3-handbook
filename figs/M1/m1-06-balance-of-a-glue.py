"""M1, Chapter 6, fig:gel-balance-of-a-glue. The gel point against the balance."""

from _m1_06 import ONE, TWO, WRONG, critical, dot, graph, net, page, words

from chb.figlib import FULL, figure


@figure("m1-06-balance-of-a-glue", size=(FULL, 2.9), kind="graph",
        alt="Conversion of the scarce arms at the gel point against the balance s from 0.2 to 1. With three arms the curve falls from 1 at s = 0.5 to 0.71 at s = 1. With four arms it falls from 1 at s = 0.33 to 0.58.")
def balance_of_a_glue(c):
    page(c, FULL, 2.9)
    f = graph(c, (0.2, 1), (0.4, 1), (1.4, 1.25, 10.4, 6.6), [0.2, 0.4, 0.6, 0.8, 1], [0.4, 0.6, 0.8, 1], "balance", "conversion of the scarce arms at the gel point")
    for n, ink, dash in ((3, TWO, "dashed"), (4, ONE, "solid")):
        a = 1 / (n - 1)
        c.path([f(a + (1 - a) * k / 100, critical(n, a + (1 - a) * k / 100)) for k in range(101)], color=ink, width=2.2, dash=dash)
        dot(c, f(a, 1), "circle", ink, 0.1)
        words(c, 10.55, f(1, critical(n, 1))[1], f"{'three' if n == 3 else 'four'} arms: {critical(n, 1):.2f}", ink, "right")
    words(c, *f(0.22, 0.72), "no net", WRONG, "right")
    words(c, *f(0.22, 0.66), "on this side", WRONG, "right")
