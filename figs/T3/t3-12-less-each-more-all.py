"""T3, Chapter 12, fig:gwr-less-each-more-all. An invented firm over five years: the plastic in one bottle, and the plastic in all bottles."""

from _t3 import MASS, WRONG, page, says, words
from _t3_03 import Paper

from chb.figlib import FULL, figure


@figure("t3-12-less-each-more-all", size=(FULL, 3.0), kind="graph",
        alt="Two lines from 100 over five years. The plastic in one bottle falls to 70. The plastic in all bottles rises to 112, "
            "because the number of bottles grows from 1.0 to 1.6 million.")
def views(c):
    page(c, FULL, 3.0)
    f = Paper(c, (1.3, 8.6), (1.65, 6.5), (0, 5), (0, 125))
    f.bottom([0, 1, 2, 3, 4, 5], "years")
    f.left([0, 25, 50, 75, 100, 125], "plastic, with 100 at the start", grid=True)
    T = [0.1 * i for i in range(51)]
    each = [100 - 6 * t for t in T]
    total = [e * (1 + 0.12 * t) for e, t in zip(each, T)]
    assert round(each[-1]) == 70 and round(total[-1]) == 112
    c.path([f.at(*p) for p in zip(T, each)], color=MASS, width=2.2, dash="dashed")
    c.path([f.at(*p) for p in zip(T, total)], color=WRONG, width=2.2)
    words(c, 8.8, f.at(0, 112)[1], ["all bottles: 112", "(1.0, then 1.6 million)"], pos="right", colour=WRONG)
    words(c, 8.8, f.at(0, 70)[1], "one bottle: 70", pos="right", colour=MASS)
    says(c, 13.2, 0.35, "invented numbers")
