"""F3, Chapter 3, fig:sca-foretold-and-found. The scatter of the means of N coins in the order of the list and shuffled.

The numbers are results of our own sums from the list of shkedy2006, which has no licence and is not stored here. FOUND
takes groups of neighbours inside the packages, SHUFFLED the same masses after random.seed(1) and random.shuffle.
"""

import math

from _f3_03 import COINS_S, MEAN, READ, SPREAD

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SIZES = [1, 2, 4, 5, 10, 16, 25, 50, 125, 250]
FOUND = [0.0344, 0.0256, 0.0195, 0.0189, 0.0147, 0.0129, 0.0126, 0.0093, 0.0077, 0.0076]
SHUFFLED = [0.0344, 0.0245, 0.0173, 0.0150, 0.0100, 0.0079, 0.0065, 0.0048, 0.0021, 0.0014]
for _n, _v in zip(SIZES, SHUFFLED, strict=True):          # the law, within twice the uncertainty of a standard deviation
    assert abs(_v / (COINS_S / math.sqrt(_n)) - 1) < 2 / math.sqrt(2 * (2000 // _n - 1)) + 0.01
assert abs(FOUND[-1] / (COINS_S / math.sqrt(250)) - 3.5) < 0.05 and abs(FOUND[6] / (COINS_S / 5) - 1.83) < 0.01


@figure("f3-03-foretold-and-found", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="A graph with two logarithmic axes. The line of the law falls from 0.034 grams for one coin to 0.0022 grams for "
            "250. Full dots for neighbours in the list start on the line, leave it from four coins on and level off at "
            "0.0076 grams. Open dots for the shuffled coins stay on the line or close to it.")
def foretold_and_found(c):
    log = math.log10
    f = ph.Frame(c, (0, 2.5), (log(0.001), log(0.045)))
    xt, yt = [1, 2, 5, 10, 25, 50, 125, 250], [0.001, 0.003, 0.01, 0.03]
    f.axes("N", "", xticks=[log(t) for t in xt], xticklabels=[str(t) for t in xt], yticks=[log(t) for t in yt],
           yticklabels=["0.001", "0.003", "0.01", "0.03"], over=(0.05, 0.02))
    c.text(f(0, log(0.056)), "scatter of the mean in g", pos="right", gap=0)
    c.path([f(0, log(COINS_S)), f(log(250), log(COINS_S / math.sqrt(250)))], color=SPREAD, width=1.3)
    for n, v in zip(SIZES[1:], SHUFFLED[1:], strict=True):
        c.point(f(log(n), log(v)), color=READ, r=2.6, hollow=True)
    for n, v in zip(SIZES, FOUND, strict=True):
        c.point(f(log(n), log(v)), color=MEAN, r=2.6)
    c.text(f(log(28), log(0.0148)), "neighbours in the list", pos="right", gap=0, color=MEAN)
    c.text(f(log(4), log(0.0053)), "shuffled", pos="right", gap=0, color=READ)
    c.label(f(log(3), log(0.0125)), r"s/\sqrt{N}", pos="left", gap=0, color=SPREAD)
