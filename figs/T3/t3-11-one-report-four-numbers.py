"""T3, Chapter 11, fig:fpr-four. Four numbers of uses from one report, with their questions."""

from _t3 import GREY, MASS, page, says, words
from _t3_11 import REPORT, bar

from chb.figlib import figure

ASK = (["Each thin bag makes one trip."], ["40.3 of 100 thin bags", "line a bin."], ["Each thin bag", "lines a bin."], ["Each thin bag", "makes three trips."])


@figure("t3-11-one-report-four-numbers", size=(5.3, 2.7), kind="graph", aspect="auto",
        alt="Four lying bars with the uses of a cotton bag until the tie. If each thin bag makes one trip: 131 uses, 2.5 years. If 40.3 of 100 thin bags line a bin: 173 uses, 3.3 years. If each thin bag lines a bin: 327 uses, 6.3 years. If each thin bag makes three trips: 393 uses, 7.6 years.")
def fig(c):
    page(c, 5.3, 2.7)
    x0, k = 5.4, 4.9 / 400
    for i, (n, ask) in enumerate(zip(REPORT, ASK)):
        y = 5.4 - 1.25 * i
        bar(c, x0, y, n * k, 0.7, MASS)
        words(c, x0 - 0.2, y + 0.35, ask, pos="left")
        words(c, x0 + n * k + 0.12, y + 0.35, f"{n} uses, {n / 52:.1f} years", pos="right")
    c.segment((x0, 1.35), (x0, 6.4), color=GREY, width=1.0)
    says(c, 13.2, 0.4, "modelled in a report of 2011; the years are ours")
