"""F3, Chapter 8, fig:two-thousand-dots. A thousand recipes: 100 are better, and each is tested once."""

from _f3_08 import AIR, MADE, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GOOD, FOUND, LIMIT = 100, 80, 5                  # good recipes, found of 100 good ones, false alarms in 100
FALSE = 900 * LIMIT // 100
assert FALSE == 45 and FOUND + FALSE == 125 and FALSE / (FOUND + FALSE) == 0.36 and 1000 - GOOD - FALSE == 855


@figure("f3-08-thousand-dots", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="A thousand small squares. A narrow block of 100 on the left has 80 full squares and 20 pale ones. The wide block of "
            "900 on the right has one full row of 45 at the bottom, and the other 855 are grey.")
def thousand_dots(c):
    f = ph.Frame(c, (-0.5, 52.5), (-3.2, 22.5))
    size = 0.78
    for column in range(50):
        for row in range(20):
            good = column < 5
            x = column + (0 if good else 1.6)
            if good:
                fill = AIR if row < 16 else tint(AIR, 0.65)
            else:
                fill = MADE if row == 0 else "#DDDDDD"
            c.polygon([f(x, row), f(x + size, row), f(x + size, row + size), f(x, row + size)], fill=fill, color=fill, width=0.1)
    c.text(f(0, 21.4), "100 better", pos="right", gap=0, color=AIR)
    c.text(f(29, 21.4), "900 no better", pos="center")
    c.text(f(0, -1.5), "80 real hits", pos="right", gap=0, color=AIR)
    c.text(f(29, -1.5), "45 false hits (the lowest row)", pos="center", color=MADE)
