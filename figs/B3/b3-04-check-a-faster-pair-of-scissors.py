"""B3, Chapter 4, fig:rpl-check-scissors. Three enzymes with the loss of right letters and the errors that stay: A (0, all), B (4.8 percent, one in 100), C (33 percent, one in 1000)."""

import math

from _b3 import page
from _b3_01 import plot, words
from chb.figlib import FULL, figure

ENZYMES = {"A": (0, 1), "B": (4.8, 0.01), "C": (33, 0.001)}


@figure("b3-04-check-a-faster-pair-of-scissors", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A graph with three points. A lies at no loss and all errors stay. B lies at a loss of 5 percent and one error in 100 stays. C lies at a loss of 33 percent and one error in 1000 stays.")
def scissors_check(c):
    page(c, FULL, 2.3)
    at = plot(c, 2.4, 1.3, 9.6, 3.65, (0, 40), (-3, 0), (0, 10, 20, 30, 40), (-3, -2, -1, 0), "right letters that are lost, percent", "errors that stay",
              ywords=["1 in 1000", "1 in 100", "1 in 10", "all"])
    for name, (loss, stay) in ENZYMES.items():
        p = at(loss, math.log10(stay))
        c.circle(p, 0.15, fill="#1E3A8A", color="white", width=0.8)
        words(c, p[0] + 0.28, p[1] + (0.25 if loss else -0.3), name, "right")
