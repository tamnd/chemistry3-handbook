"""S15, Chapter 12, fig:sig-which-digits-count. The digits that count in 0.0050, 5.0, 5.00 and 5 times ten squared."""

from _s15 import STRUT, page
from _s15_12 import SAID

from chb.figlib import FULL, figure

CELLS = ((1.8, "0.0050", 4, 6, "2 digits"), (5.2, "5.0", 0, 3, "2 digits"), (8.3, "5.00", 0, 4, "3 digits"), (11.6, "5", 0, 1, "1 digit"))
STEP = 0.3


@figure("s15-12-which-digits-count", size=(FULL, 1.0), kind="drawing",
        alt=("Four numbers with a box round the digits that count. In 0.0050 the box holds the last two digits, 5 and 0. In 5.0 it holds two "
             "digits, in 5.00 three digits, and in 5 times ten squared only the 5."))
def draw(c):
    page(c, FULL, 1.0)
    for x, digits, a, b, words in CELLS:
        left = x - STEP * (len(digits) - 1) / 2 - (0.55 if len(digits) == 1 else 0)
        for k, d in enumerate(digits):
            c.text((left + STEP * k, 1.65), STRUT + d, size="Large")
        c.rounded_rect(left + STEP * a - 0.19, 1.3, left + STEP * (b - 1) + 0.19, 2.0, 0.06, color=SAID, width=1.4)
        if len(digits) == 1:
            c.label((left + 0.3, 1.68), r"\times\, 10^{2}", pos="right", size="Large")
        c.text((x, 0.7), STRUT + words)
