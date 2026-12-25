"""M1, Chapter 5, fig:flr-sample-of-forty-chains. The first forty chains of the sheet of digits, as bars in their order."""

from _m1_05 import GREY, ONE, TWO, cut, graph, page, sheet, words

from chb.figlib import FULL, figure


@figure("m1-05-sample-of-forty-chains", size=(FULL, 2.8), kind="particles",
        alt="Forty bars side by side, one for each chain in the order in which they were drawn. Their heights jump between 1 and 39 units without a rule. Most bars are below the dashed line at 10 units, and a few stand far above it.")
def forty(c):
    page(c, FULL, 2.8)
    lengths = cut(sheet())[0][:40]
    assert sum(lengths) == 370 and max(lengths) == 39
    f = graph(c, (0, 41), (0, 40), (1.2, 1.25, 12.6, 6.2), [1, 10, 20, 30, 40], range(0, 41, 10), "number of the chain, in the order of the digits", "length, units")
    for k, n in enumerate(lengths, 1):
        x0, x1 = f(k - 0.34, 0)[0], f(k + 0.34, 0)[0]
        c.polygon([(x0, 1.25), (x1, 1.25), (x1, f(k, n)[1]), (x0, f(k, n)[1])], fill=ONE, color=None)
    c.segment(f(0, 10), f(41, 10), color=TWO, width=1.4, dash="dashed")
    words(c, 12.6, f(0, 10)[1] + 0.26, "mean by the rule: 10", colour=TWO, pos="left")
