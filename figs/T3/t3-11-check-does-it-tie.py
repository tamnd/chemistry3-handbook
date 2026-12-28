"""T3, Chapter 11, fig:fpr-check-tie. The check question: three pairs of lines."""

from _t3 import MASS, page, says, words
from _t3_11 import PAPER, graph, tie

from chb.figlib import figure

PAIRS = (("P", 0.6, 0.02, 0.02), ("Q", 0.6, 0.04, 0.01), ("R", 0.3, 0.02, 0.03))         # name, making, one use thrown away, one use lasting
assert [tie(m, a, b) for _, m, a, b in PAIRS][0] is None and round(tie(0.6, 0.04, 0.01)) == 20 and tie(0.3, 0.02, 0.03) is None


@figure("t3-11-check-does-it-tie", size=(5.3, 2.4), kind="graph", aspect="auto",
        alt="Three small graphs with the sum against the uses from 0 to 40. In each a dashed line starts at zero and a solid line starts higher. P: the two lines run side by side. Q: the dashed line is steeper and meets the solid one after 20 uses at 0.8 kilograms. R: the solid line is the steeper one.")
def fig(c):
    page(c, 5.3, 2.4)
    for k, (name, make, once, use) in enumerate(PAIRS):
        x = 0.95 + 4.4 * k
        f = graph(c, (x, 1.75, x + 3.3, 4.9), (0, 40), (0, 1.6), [0, 20, 40], [0, 0.4, 0.8, 1.2, 1.6], "uses", "")
        f.curve(((0, 40), (0, 40 * once)), color=PAPER, width=1.7, dash="dashed")
        f.curve(((0, 40), (make, make + 40 * use)), color=MASS, width=1.7)
        words(c, x + 1.65, 5.45, name)
    says(c, 13.2, 0.3, "invented numbers, kg CO$_2$e; solid: the thing that lasts")
