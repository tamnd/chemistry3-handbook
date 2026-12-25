"""M1, Chapter 10: width falls with length."""

from _m1_10 import ONE, dot, graph, page, words

from chb.figlib import FULL, figure


H = 2.3


@figure("m1-10-width-falls-with-length", size=(FULL, H), aspect="auto", kind="graph",
        alt="Dispersity against the mean length from 1 to 100 units. The curve begins at 2, is 1.2 at 5 units, 1.05 at 20 and 1.01 at 100. A grey dashed line stays at 2.")
def narrower(c):
    page(c, FULL, H)
    f = graph(c, (0, 100), (1, 2.2), (1.4, 1.2, 12.9, 5.0), (0, 20, 40, 60, 80, 100), (1, 1.2, 1.4, 1.6, 1.8, 2), "mean length in units", "Đ")
    f.curve(lambda x: 2, 0, 100, color="muted", width=1.4, dash="dashed", n=2)
    f.curve(lambda x: 1 + 1 / x, 1, 100, color=ONE, width=1.9, n=300)
    for x, t in ((5, "1.2"), (20, "1.05"), (100, "1.01")):
        dot(c, f(x, 1 + 1 / x))
        words(c, *f(x, 1 + 1 / x + 0.03), t, ONE, "above" if x > 5 else "above right")
    words(c, *f(50, 1.92), "ends by chance", "mutedtext")
    words(c, *f(32, 1.32), "equal age", ONE)
