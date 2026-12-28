"""T6, Chapter 6, fig:rwy-check-one-layer. Check question: the sheet of an invented firm with one answer for each layer."""

from _t6 import REMOVED, page, rect, says, words
from _t6_06 import LAYERS, PALE

from chb.figlib import FULL, figure


@figure("t6-06-check-one-layer", size=(FULL, 2.9), kind="drawing",
        alt="A sheet with six rows. Know the danger: the measured twice, by two people. Small amount: slow feed, checked each hour. "
            "Cooling: one pump, power from the grid. Alarm and watch: a bell, power from the grid. A way out for the pressure: it "
            "will not be needed. People outside: the neighbours would only worry.")
def views(c):
    page(c, FULL, 2.9)
    ROWS = ("measured twice, by two people", "slow feed, checked each hour", "one pump, power from the grid", "a bell, power from the grid", "“We will not need it.”", "“They would only worry.”")
    for k, (layer, what) in enumerate(zip(LAYERS, ROWS)):
        y = 6.3 - 0.95 * k
        if k % 2 == 0:
            rect(c, 0.2, y - 0.475, 13.25, y + 0.475, colour=None, width=0, fill=PALE)
        words(c, 0.4, y, layer, pos="right", gap=0)
        words(c, 6.6, y, what, pos="right", gap=0, colour=REMOVED)
    words(c, 0.4, 7.0, "layer", pos="right", gap=0, colour="mutedtext")
    words(c, 6.6, 7.0, "what the firm wrote", pos="right", gap=0, colour="mutedtext")
    says(c, 13.2, 0.35, "invented firm")
