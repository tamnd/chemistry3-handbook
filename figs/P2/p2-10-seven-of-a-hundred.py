"""P2, Chapter 10, fig:sto-seven. What the water offers to a stalactite in a century, and what stays."""

import math

from _p2_10 import CLEAR, MARK, STONE, STONE_LINE

from chb.figlib import FULL, figure

STAYS = math.pi * 5 ** 2 * 1 * 2.71                    # g: a disc of 5 cm radius and 1 cm height
LITRES = 0.040 * 24 * 365.25 * 100
OFFER = LITRES * 0.090                                 # g
assert round(STAYS, -1) == 210 and round(LITRES, -3) == 35000 and round(OFFER, -2) == 3200
SHARE = round(100 * STAYS / OFFER)
assert SHARE == 7


@figure("p2-10-seven-of-a-hundred", size=(FULL, 2.9), kind="drawing",
        alt="Left the lower end of a stalactite, 10 cm wide, with a new disc of 1 cm in dark green at the tip and the label 0.21 kg "
            "stays. Right a square of a hundred small squares, 3.2 kg in all. Seven of them are dark green and stay, and 93 are pale "
            "and drip off.")
def seven(c):
    s = 0.46                                           # page units for one centimetre
    left, right, tip = 3.0 - 5 * s, 3.0 + 5 * s, 3.4
    c.path([(left, tip), (right, tip), (right, 9.6), (left, 9.6)], closed=True, color=None, fill=STONE)
    for x in (left, right):
        c.segment((x, tip), (x, 9.6), color=STONE_LINE, width=0.9)
    c.path([(left, tip - s), (right, tip - s), (right, tip), (left, tip)], closed=True, color=STONE_LINE, width=0.7, fill=MARK)
    c.circle((3.0, tip - s - 0.35), 0.2, color="ink", width=0.5, fill=CLEAR)
    c.arrow((3.0, 2.0), (3.0, 0.4), color="muted", width=1.0)
    c.segment((left, 10.0), (right, 10.0), color="ink", width=0.8)
    for x in (left, right):
        c.segment((x, 9.8), (x, 10.2), color="ink", width=0.8)
    c.text((3.0, 10.6), "10 cm")
    c.text((right + 0.5, tip - s / 2), "1 cm in a century,", pos="right", gap=0)
    c.text((right + 0.5, tip - s / 2 - 0.8), "0.21 kg", pos="right", gap=0, color=MARK)
    x0, y0, a = 14.0, 1.0, 0.86
    for k in range(100):
        i, j = k % 10, k // 10
        x, y = x0 + a * i, y0 + a * j
        c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, color="white", width=0.8,
               fill=MARK if k < SHARE else STONE)
    c.text((x0 + 5 * a, 10.4), "35,000 L bring 3.2 kg")
    c.text((x0 + 10 * a + 0.4, y0 + a / 2), "7 stay", pos="right", gap=0, color=MARK)
    c.text((x0 + 10 * a + 0.4, y0 + 5.5 * a), "93 drip off", pos="right", gap=0)
