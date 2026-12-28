"""T3, Chapter 4, fig:svt-purchase. What a plant must buy for 100 kg in each batch."""

from _t3 import GONE, ROUND, page, says, words
from _t3_04 import bar, beside

from chb.figlib import figure


@figure("t3-04-purchase-halves", size=(5.3, 2.4), kind="graph", aspect="auto",
     alt="Four bars of what a plant must buy when 100 kg go into each batch: 20 kg at a return of 80 percent, 10 kg at 90, 5 kg at 95 and 1 kg at 99 percent.")
def purchase(c):
    page(c, 5.3, 2.4)
    words(c, 0.3, 5.65, "comes back", pos="right", colour=ROUND)
    words(c, 3.2, 5.65, "must be bought for each batch", pos="right", colour=GONE)
    for k, r in enumerate((80, 90, 95, 99)):
        y = 4.55 - 0.95 * k
        words(c, 1.9, y + 0.28, f"{r}\\%", pos="left", colour=ROUND)
        bar(c, 3.2, y, 0.4 * (100 - r), 0.56, GONE, hatch=True)
        beside(c, (3.2 + 0.4 * (100 - r), y + 0.28), f"{100 - r} kg", "right", 0.15)
    says(c, 13.2, 0.4, "computed for 100 kg in each batch")
