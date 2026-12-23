"""S15, Chapter 12, fig:sig-one-digit-and-a-power. Four numbers cut to one digit and a power of ten."""

from math import floor, log10

from _s15 import MARK, page
from _s15_12 import N_A, card

from chb.figlib import FULL, figure

CASES = ((58.44, "58.44", 6, 1), (0.0117, "0.0117", 1, -2), (18.02, "18.02", 2, 1), (N_A, r"6.02 \times 10^{23}", 6, 23))
for value, _, d, p in CASES:
    assert floor(log10(value)) == p and round(value / 10.0 ** p) == d


@figure("s15-12-one-digit-and-a-power", size=(FULL, 1.35), kind="drawing",
        alt=("Four numbers with an arrow down from each. 58.44 becomes 6 times 10. 0.0117 becomes 1 times ten to the minus 2. 18.02 becomes "
             "2 times 10. 6.02 times ten to the 23 becomes 6 times ten to the 23."))
def draw(c):
    page(c, FULL, 1.35)
    for k, (_, before, d, p) in enumerate(CASES):
        x = 1.85 + 3.25 * k
        card(c, x - 1.45, 0.15, x + 1.45, 1.15)
        c.label((x, 2.9), before, pos="center", size="large")
        c.arrow((x, 2.4), (x, 1.3), color=MARK)
        c.label((x, 0.65), rf"{d} \times 10" + (f"^{{{p}}}" if p != 1 else ""), pos="center", size="large")
