"""T3, Chapter 11, fig:fpr-wins. The still picture of the moving figure: ratio 1.5, spread 0.30, nothing shared."""

import math

from _t3 import MASS, page, says, words
from _t3_11 import PAPER, right
from _t3_11 import graph

from chb.figlib import figure

RATIO, S = 1.5, 0.30


def hill(x, mid):
    return math.exp(-(math.log(x / mid) / S) ** 2 / 2) / x


@figure("t3-11-fpr-how-often-wins-b", size=(5.3, 3.0), kind="graph", aspect="auto",
        alt="Two smooth hills over the result from 0 to 6. A has its middle at 1, B has its middle at 1.5 and is wider and lower. Above them the words: B is larger in 83 of 100 pairs.")
def fig(c):
    page(c, 5.3, 3.0)
    f = graph(c, (1.0, 1.85, 12.7, 6.4), (0, 6), (0, 1.15), range(7), [], "result, divided by the middle of A", "")
    top = hill(math.exp(-S * S), 1)
    xs = [0.02 * i for i in range(5, 301)]
    f.curve((xs, [hill(x, 1) / top for x in xs]), color=MASS, width=1.8)
    f.curve((xs, [hill(x, RATIO) / top for x in xs]), color=PAPER, width=1.8, dash="dashed")
    words(c, *f(0.62, 0.9), "A", pos="left", colour=MASS)
    words(c, *f(1.95, 0.6), "B, ratio 1.50, spread 0.30", pos="right", colour=PAPER)
    words(c, *f(2.6, 0.95), f"B is larger in {100 * right(RATIO, S, S):.0f} of 100 pairs", pos="right")
    says(c, 13.2, 0.3, "computed for two log-normal hills")
