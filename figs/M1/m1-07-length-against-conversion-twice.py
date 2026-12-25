"""M1, Chapter 7: length against conversion twice."""

import math

from _m1_07 import ONE, TWO, graph, page, words

from chb.figlib import FULL, figure


H = 2.5


@figure("m1-07-length-against-conversion-twice", size=(FULL, H), aspect="auto", kind="graph",
        alt="Mean length against the share that has reacted. The dashed curve of step growth stays near 1 to 3 until the share is 0.7 and then shoots up to "
            "20 at 0.95. The solid curve of chain growth begins at 17.6 and falls slowly to about 6.")
def twice(c):
    page(c, FULL, H)
    f = graph(c, (0, 1), (0, 21), (1.3, 1.15, 9.4, 5.6), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 5, 10, 15, 20), "share that has reacted", "mean length of all chains, in units")
    f.curve(lambda p: 1 / (1 - p), 0, 0.951, color=TWO, width=1.8, dash="dashed", n=160)
    f.curve(lambda x: 17.6 * x / -math.log(1 - x), 0.0005, 0.96, color=ONE, width=1.8, n=160)
    words(c, 9.7, 4.4, "chain growth", ONE, "right")
    words(c, 9.7, 3.98, "long at once", "mutedtext", "right")
    words(c, 9.7, 2.6, "step growth", TWO, "right")
    words(c, 9.7, 2.18, "long only at the end", "mutedtext", "right")
    c.segment((9.62, 4.4), f(0.2, 17.6 * 0.2 / -math.log(0.8)), color=ONE, width=0.5)
    c.segment((9.62, 2.6), f(0.8, 5), color=TWO, width=0.5)
