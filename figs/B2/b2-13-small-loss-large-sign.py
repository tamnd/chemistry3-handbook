"""B2, Chapter 13, small loss large sign."""

from _b2_13 import CLOSED, GREY, PHOSPHATE, UP, curve, dot, graph, page, store, words

from chb.figlib import FULL, figure

H = 2.7


@figure("b2-13-small-loss-large-sign", size=(FULL, H), kind="graph",
        alt="Three curves against the loss of ATP from 0 to 20 percent. ATP divided by its start falls from 1 to 0.8. ADP rises to about 3. AMP rises steeply to more than 10. At a loss of 10 percent AMP has 4.4 times its start.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 20), (0, 12), (1.3, 1.3, 11.4, 5.9), (0, 5, 10, 15, 20), range(0, 13, 2), "loss of ATP, percent", "times the value at the start", down=0.9)
    start = store(1.85)
    ends = {}
    for k, (name, ink) in enumerate((("ATP", PHOSPHATE), ("ADP", UP), ("AMP", CLOSED))):
        def g(x, k=k):
            return store(1.85 * (1 - x / 100))[k] / start[k]
        curve(c, f, g, 0, 20, ink, width=2.0)
        ends[name] = g(20)
        dot(c, f(10, g(10)), ink, 0.11)
        words(c, 11.6, f(20, g(20))[1], name, ink, pos="right")
    ten = store(1.85 * 0.9)[2] / start[2]
    assert 4.4 < ten < 4.7 and ends["AMP"] > 10
    c.segment(f(10, 0), f(10, ten), color=GREY, width=0.9, dash="dotted")
    words(c, f(9.6, 0)[0], f(0, ten + 0.5)[1], f"{ten:.1f} times", CLOSED, pos="left")
