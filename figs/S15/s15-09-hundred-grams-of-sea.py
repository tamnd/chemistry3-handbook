"""S15, Chapter 9, fig:mlr-hundred-grams-of-sea. A hundred small squares, one for each gram."""

from _s15 import MARK, WATER, page
from _s15_09 import DOT, words

from chb.figlib import FILL, FULL, figure, tint

SALTS = 3.5


@figure("s15-09-hundred-grams-of-sea", size=(FULL, 2.2), kind="drawing",
        alt="A square of 100 small squares. Three and a half of them, at the lower left, have the colour of the salts. The other 96 and a half are water.")
def f(c):
    page(c, FULL, 2.2)
    x0, y0, s = 1.6, 0.3, 0.5
    c.path([(x0, y0), (x0 + 10 * s, y0), (x0 + 10 * s, y0 + 10 * s), (x0, y0 + 10 * s)], closed=True, color=None, fill=tint(WATER, 0.86), layer=FILL)
    c.path([(x0, y0), (x0 + SALTS * s, y0), (x0 + SALTS * s, y0 + s), (x0, y0 + s)], closed=True, color=None, fill=tint(DOT, 0.35), layer=FILL)
    for k in range(11):
        c.segment((x0 + s * k, y0), (x0 + s * k, y0 + 10 * s), color="muted", width=0.45)
        c.segment((x0, y0 + s * k), (x0 + 10 * s, y0 + s * k), color="muted", width=0.45)
    c.rounded_rect(x0, y0, x0 + 10 * s, y0 + 10 * s, 0.01, width=1.0)
    c.segment((x0 + 9.5 * s, y0 + 6.5 * s), (7.4, 3.55), color=MARK, width=0.7)
    words(c, 7.5, 3.75, ["96.5 g of water", r"96.5\,\% of the whole"], pos="right", gap=0)
    c.path([(x0 + 3.2 * s, y0 + 0.5 * s), (6.95, 0.55), (7.4, 0.95)], color=MARK, width=0.7)
    words(c, 7.5, 1.15, ["3.5 g of salts", r"3.5\,\% of the whole"], pos="right", gap=0)
