"""M1, Chapter 5, fig:flr-dispersity-goes-to-two. The dispersity 1 + p against the conversion."""

from _m1_05 import ONE, dot, graph, page, words

from chb.figlib import FULL, figure

W = FULL * 0.95


@figure("m1-05-dispersity-goes-to-two", size=(W, 2.6), kind="graph",
        alt="The dispersity from 1 to 2 against the conversion from 0 to 100 percent. It is a straight line from 1 to 2. Marks stand at 50 percent with 1.5, at 90 percent with 1.9 and at 98 percent with 1.98.")
def rise(c):
    page(c, W, 2.6)
    f = graph(c, (0, 100), (1, 2), (1.2, 1.25, 11.9, 5.7), range(0, 101, 10), [1, 1.25, 1.5, 1.75, 2], "conversion, percent", "dispersity", yl=["1", "1.25", "1.5", "1.75", "2"])
    c.path([f(0, 1), f(100, 2)], color=ONE, width=1.9)
    for p, side in ((50, "below right"), (90, "below right"), (98, "above left")):
        x = p / 100
        d = ((1 + x) / (1 - x)) * (1 - x)
        dot(c, f(p, d), colour=ONE, r=0.1)
        words(c, *f(p, d), f"{d:.2f}" if p == 98 else f"{d:.1f}", pos=side, gap=5)
