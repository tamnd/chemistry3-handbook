"""B3, Chapter 6, fig:trx-chance-need. The chance places of a signal of n letters on both strands of E. coli (9.28 million letters) and of a human set (6.11 billion letters). The moving figure is interactive/chance-against-need."""

import math

from _b3 import EDGE, WRONG, page
from _b3_01 import plot, words
from _b3_06 import HUMAN, MACHINE, PLACES, chance
from chb.figlib import FULL, figure


@figure("b3-06-chance-against-need", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Two falling straight lines on an axis with factors of a thousand. The number of chance places against the letters of the signal. The line of E. coli goes through 2266 at six letters and through one between 11 and 12 letters. The line of the human genome goes through 1.5 million at six letters and through one between 16 and 17.")
def chance_against_need(c):
    page(c, FULL, 2.75)
    if not chance(12) < 1 < chance(11) or not chance(17, HUMAN) < 1 < chance(16, HUMAN) or round(chance(6, HUMAN) / 1e6, 2) != 1.49:
        raise ValueError("the text has other numbers")
    at = plot(c, 2.1, 1.25, 10.9, 4.9, (0, 20), (-3, 10), (0, 5, 10, 15, 20), (-3, 0, 3, 6, 9), "letters in the signal", "places by chance",
              ywords=["0.001", "1", "1000", "1 million", "1 billion"])
    c.segment(at(0, 0), at(20, 0), color=EDGE, width=1.2, dash="dashed")
    for total, ink, n0, name, where in ((PLACES, MACHINE, 6, "E. coli", (2.0, 3.4)), (HUMAN, WRONG, 6, "human", (8.1, 5.6))):
        def f(n, total=total):
            return math.log10(chance(n, total))
        last = min(20.0, (math.log10(total) + 3) / math.log10(4))
        c.segment(at(0, f(0)), at(last, f(last)), color=ink, width=2.4)
        for n in range(1, int(last) + 1):
            c.circle(at(n, f(n)), 0.07, fill=ink, color="white", width=0.6)
        c.circle(at(n0, f(n0)), 0.13, fill=ink, color="white", width=0.9)
        words(c, *at(*where), name, "right", ink)
