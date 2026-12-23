"""S13, Chapter 6, fig:tea-eleven-bars-no-words. Eleven bars true to one another, with no words: the prices of sodium."""

from _s13 import page
from _s13_06 import PRICES, bars

from chb.figlib import FULL, figure


@figure("s13-06-eleven-bars-no-words", size=(FULL, 2.9), kind="graph",
        alt="Eleven bars side by side on a line, with no words and no numbers. The first bar is so low that it is only a line "
            "on the ground. The next eight are low and grow a little from one to the next. The last two are about five times as "
            "high as the one before them.")
def eleven(c):
    page(c, FULL, 2.9)
    bars(c, (0.7, 0.5, 12.8, 7.0), PRICES["Na"], 1700)
