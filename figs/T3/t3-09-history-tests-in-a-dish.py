"""T3, Chapter 9, fig:dlt-history-tests-in-a-dish. A story: the test for harm moved from a whole animal, to a slice of one organ, to
cells in a dish, to a formula in a computer. Each step is faster and cheaper and sees less. Beside each stands what it cannot say.
No real test, no real substance, no harm in detail."""

from _t3 import GREY, WATER, arrow, page, says, words
from chb.figlib import figure


@figure("t3-09-history-tests-in-a-dish", size=(5.3, 2.6), kind="story",
        alt="Four stations left to right, joined by arrows: a whole animal, a slice of one organ, cells in a dish, and a formula in a "
            "computer. Each step is faster and cheaper than the one before. Under each is what it cannot answer: the animal is slow "
            "and is not a human, the slice is only one organ, the dish is not a whole body, and the computer never touched the "
            "molecule.")
def history(c):
    page(c, 5.3, 2.6)
    y = 4.2
    stations = [("a whole", "animal", "slow, and", "not a human"),
                ("a slice of", "one organ", "only", "one organ"),
                ("cells in", "a dish", "not a", "whole body"),
                ("a formula in", "a computer", "never touched", "the molecule")]
    xs = [1.9, 5.1, 8.3, 11.5]
    for x, (a, b, q1, q2) in zip(xs, stations):
        words(c, x, y, [a, b], colour="ink", size="small")
        words(c, x, y - 1.5, ["cannot say:", q1, q2], colour=WATER, size="small")
    for x0, x1 in zip(xs[:-1], xs[1:]):
        arrow(c, [(x0 + 0.9, y), (x1 - 0.9, y)], colour=GREY)
    words(c, 13.46 / 2, 6.3, "faster and cheaper to the right, and seeing less", colour="ink", size="small")
    says(c, 13.2, 0.35, "our sketch of a long history")
