"""T3, Chapter 9, fig:dlt-thousand-dots. A thousand molecules: 100 harmful, 900 harmless. A test that finds 80 of 100 and clears
80 of 100 raises 80 right alarms and 180 false ones, so a yes is worth 80 of 260, about 31 percent. The counts are invented round
numbers, chosen to make the share plain."""

from _t3 import page, says, words
from _t3_09 import ASK, thousand
from chb.figlib import figure

HARMFUL, FOUND, FALSE = 100, 80, 180


@figure("t3-09-thousand-dots", size=(5.3, 3.4), kind="drawing",
        alt="A grid of a thousand small marks. A hundred are filled dots, the harmful ones; nine hundred are empty rings, the "
            "harmless. A larger ring is drawn round every mark the test calls harmful: round 80 of the 100 filled dots, and round "
            "180 of the 900 empty ones. So of 260 marks the test shouts at, only 80 were truly harmful.")
def dots(c):
    page(c, 5.3, 3.4)
    low = thousand(c, 1.6, 7.6, HARMFUL, FOUND, FALSE)
    y = low - 0.7
    words(c, 1.6, y, "filled: harmful (100)", colour="ink", pos="right", size="small")
    words(c, 5.6, y, "ring: harmless (900)", colour="ink", pos="right", size="small")
    words(c, 9.4, y, "big ring: test said harmful", colour=ASK, pos="right", size="small")
    words(c, 1.6, y - 0.6, "alarms: 80 right + 180 false = 260, so a yes is worth 80 of 260, about 31 percent",
          colour="ink", pos="right", size="small")
    says(c, 13.2, y - 1.2, "invented round numbers for one molecule in ten harmful")
