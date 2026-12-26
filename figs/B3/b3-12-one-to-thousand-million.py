"""B3, Chapter 12, fig:pcr-growth. (1 + y)^n for the yields 1, 0.9 and 0.8."""

import math

from _b3 import DNA, page
from _b3_01 import plot, words
from _b3_12 import TO_LEFT, TO_RIGHT
from chb.figlib import FULL, figure


@figure("b3-12-one-to-thousand-million", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Copies on a log scale against the cycle for three yields. All three lines begin at one copy. After thirty cycles the yield 1 gives 1.07 times ten to the ninth, 0.9 gives 2.3 times ten to the eighth, and 0.8 gives 4.6 times ten to the seventh.")
def growth(c):
    page(c, FULL, 2.7)
    at = plot(c, 2.2, 1.15, 7.6, 4.9, (0, 30), (0, 9.5), [0, 10, 20, 30], [0, 3, 6, 9], "cycle", "copies", ywords=["1", "$10^3$", "$10^6$", "$10^9$"])
    for y, ink, word in ((1.0, DNA, r"$1.07 \times 10^9$"), (0.9, TO_LEFT, r"$2.3 \times 10^8$"), (0.8, TO_RIGHT, r"$4.6 \times 10^7$")):
        e = 30 * math.log10(1 + y)
        c.path([at(0, 0), at(30, e)], color=ink, width=1.8)
        v = at(30, e)[1] + (0.12 if y == 1 else 0 if y == 0.9 else -0.18)
        words(c, 10.0, v, f"yield {y:g}: {word}", "right", ink)
