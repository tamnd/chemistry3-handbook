"""S15, Chapter 12, fig:sig-worst-case-or-likely. The results of 121 pairs of errors."""

from itertools import product

from _s15 import STRUT, page
from _s15_12 import SEEN, line

from chb.figlib import FULL, figure, tint

PAIRS = [a + b for a, b in product(range(-5, 6), repeat=2)]
INNER = sum(abs(s) <= 5 for s in PAIRS)
assert (len(PAIRS), INNER, PAIRS.count(10), PAIRS.count(-10)) == (121, 91, 1, 1)


@figure("s15-12-worst-case-or-likely", size=(FULL, 1.9), kind="graph",
        alt=("Twenty-one columns from minus ten to plus ten thousandths of a gram. The middle one counts 11 pairs, and each step to the side "
             "counts one less, down to 1 at each end. The eleven columns from minus five to plus five are darker and hold 91 of the 121 "
             "pairs."))
def draw(c):
    page(c, FULL, 1.9)
    x = line(c, 1.6, 11.6, 0.85, -10, 10, (-10, -5, 0, 5, 10), digits=0, unit="", more=0.4)
    for s in range(-10, 11):
        n = PAIRS.count(s)
        c.path([(x(s) - 0.2, 0.85), (x(s) + 0.2, 0.85), (x(s) + 0.2, 0.85 + 0.28 * n), (x(s) - 0.2, 0.85 + 0.28 * n)], closed=True, width=0.6,
               fill=tint(SEEN, 0.35 if abs(s) <= 5 else 0.85))
    c.text((x(0), 4.2), STRUT + "11 pairs")
    c.text((x(10), 1.4), STRUT + "1 pair")
    c.text((x(-10), 1.4), STRUT + "1 pair")
    c.text((2.9, 3.5), STRUT + "dark: 91 of 121 pairs")
    c.text((11.0, 3.5), STRUT + "error of the loss,")
    c.text((11.0, 3.05), STRUT + "in thousandths")
    c.text((11.0, 2.6), STRUT + "of a gram")
