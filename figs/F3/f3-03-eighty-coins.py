"""F3, Chapter 3, fig:sca-eighty-coins. Eighty coins from one package, or ten from each of the eight."""

import math

from _f3_03 import COINS_S, MEAN, READ, SPREAD, tint

from chb.figlib import WIDE, figure

SHARED = 0.0073                               # the scatter of the push of a package, in g, from eq:sca-shared-part
ONE = math.sqrt(SHARED ** 2 + COINS_S ** 2 / 80)
EIGHT = COINS_S / math.sqrt(80)
assert round(ONE, 4) == 0.0083 and round(EIGHT, 4) == 0.0038 and ONE / EIGHT > 2
UNIT = 4.6 / 0.0085


@figure("f3-03-eighty-coins", size=(WIDE, 1.9), kind="drawing",
        alt="Two rows of eight boxes, the packages. In the upper row only one box is full and the others are empty, and a "
            "bar shows an uncertainty of 0.0083 grams. In the lower row each box is filled to one eighth, and the bar is less "
            "than half as long, 0.0038 grams.")
def eighty_coins(c):
    c.text((2.95, 3.6), "coins from each package", pos="center")
    c.text((9.6, 3.6), "uncertainty of the mean", pos="center")
    for y, taken, u, colour in ((1.9, [0, 0, 0, 80, 0, 0, 0, 0], ONE, MEAN), (0.2, [10] * 8, EIGHT, SPREAD)):
        for k, n in enumerate(taken):
            x = 0.76 * k
            if n:
                h = 1.1 * n / 80
                c.polygon([(x, y), (x + 0.6, y), (x + 0.6, y + h), (x, y + h)], fill=tint(READ, 0.35), color=READ, width=0.5)
            c.path([(x, y), (x + 0.6, y), (x + 0.6, y + 1.1), (x, y + 1.1)], closed=True, color="muted", width=0.8)
            c.text((x + 0.3, y - 0.27), str(n), pos="center", size="footnotesize", color="ink" if n else "muted")
        c.polygon([(7.2, y + 0.3), (7.2 + u * UNIT, y + 0.3), (7.2 + u * UNIT, y + 0.8), (7.2, y + 0.8)], fill=tint(colour, 0.5),
                  color=colour, width=0.8)
        c.text((7.2 + u * UNIT + 0.15, y + 0.55), f"{u:.4f} g", pos="right", gap=0, color=colour)
