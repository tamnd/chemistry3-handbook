"""S15, Chapter 12, fig:sig-budget-of-the-milestone. What moves the loss of the cup, in grams."""

from _s15 import MARK, STRUT, page
from _s15_12 import SAID, SEEN, band, line

from chb.figlib import FULL, figure

ROWS = (("the two readings", -0.01, 0.01), ("gas in the liquid", -0.15, 0.0), ("gas over the liquid", -0.24, 0.0))


@figure("s15-12-budget-of-the-milestone", size=(FULL, 1.75), kind="graph",
        alt=("Bars round a zero line, in grams. The two readings go 0.01 to each side. Gas in the liquid goes up to 0.15 to the left. Gas "
             "over the liquid goes up to 0.24 to the left. Water vapour has an arrow to the right with the words the blank cup measures it."))
def draw(c):
    page(c, FULL, 1.75)
    x = line(c, 4.2, 12.0, 0.75, -0.25, 0.15, (0.0, 0.10), more=0.15)
    for v in (0.20, 0.10):
        c.segment((x(-v), 0.66), (x(-v), 0.84), width=0.8)
        c.text((x(-v), 0.39), STRUT + f"\u2212{v:.2f}")
    c.segment((x(0), 0.75), (x(0), 4.2), width=1.0)
    for k, (words, lo, hi) in enumerate(ROWS):
        y = 3.85 - 0.8 * k
        c.text((0.2, y), STRUT + words, pos="right")
        band(c, x(lo), x(hi), y, SAID if hi == 0 else SEEN, 0.42)
    c.text((x(0.01) + 0.1, 3.85), STRUT + "0.01 to each side", pos="right")
    c.text((x(0) + 0.15, 3.05), STRUT + "up to 0.15", pos="right")
    c.text((x(0) + 0.15, 2.25), STRUT + "up to 0.24", pos="right")
    c.text((0.2, 1.45), STRUT + "water that evaporates", pos="right")
    c.arrow((x(0) + 0.05, 1.6), (x(0.05), 1.6), color=MARK, width=1.6)
    c.text((x(0.05) + 0.1, 1.45), STRUT + "blank cup", pos="right")
