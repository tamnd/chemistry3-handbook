"""S15, Chapter 9, fig:mlr-check-ions. Three windows with plus ions and minus ions."""

from _s15 import WATER, page
from _s15_09 import MINUS, PLUS, dots, spread, words

from chb.figlib import FULL, figure, tint

GLASSES = [("A", 4, 8), ("B", 6, 6), ("C", 8, 4)]


@figure("s15-09-check-ions", size=(FULL, 1.95), kind="particles",
        alt="Three windows. " + " ".join(f"Glass {n}: {a} light dots and {b} dark dots." for n, a, b in GLASSES))
def f(c):
    page(c, FULL, 1.95)
    a = 3.1
    for i, (name, plus, minus) in enumerate(GLASSES):
        x, y = 0.75 + 4.37 * i, 1.35
        c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, width=1.1, fill=tint(WATER, 0.86))
        dark = spread(minus, x + 0.27, y + 0.27, x + a - 0.27, y + a - 0.27, 21 + i)
        dots(c, dark, 0.15, MINUS)
        dots(c, spread(plus, x + 0.27, y + 0.27, x + a - 0.27, y + a - 0.27, 31 + i, have=dark), 0.15, PLUS)
        words(c, x + a / 2, 0.95, name)
    dots(c, [(3.6, 0.35)], 0.15, PLUS)
    words(c, 3.9, 0.35, "plus charge", pos="right", gap=0)
    dots(c, [(7.6, 0.35)], 0.15, MINUS)
    words(c, 7.9, 0.35, "minus charge", pos="right", gap=0)
