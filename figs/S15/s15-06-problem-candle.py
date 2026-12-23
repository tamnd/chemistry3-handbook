"""S15, Chapter 6, fig:lou-problem-candle. A burning candle on a scale, before and later. Invented numbers."""

from _s15 import MARK, page, pocket_scale
from _s15_06 import candle

from chb.figlib import FULL, figure

assert f"{152.0 - 149.0:.1f}" == "3.0"


@figure("s15-06-problem-candle", size=(FULL, 1.75), kind="drawing",
        alt="Left, before: a burning candle on a scale that shows 152.0 g. Right, later: the candle is a little shorter, and the scale shows 149.0 g. Between them: 3.0 g less.")
def f(c):
    page(c, FULL, 1.75)
    for x, words, name, h in ((2.7, "152.0 g", "before", 1.75), (10.8, "149.0 g", "later", 1.6)):
        y = pocket_scale(c, x, 0.7, words, 3.4)
        candle(c, x, y, h)
        c.text((x, 0.32), name)
    c.arrow((5.2, 2.1), (8.3, 2.1), color=MARK, width=1.4)
    c.text((6.75, 2.5), "3.0 g less", color=MARK)
