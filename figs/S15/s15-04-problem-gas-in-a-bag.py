"""S15, Chapter 4, fig:kar-problem-gas-in-a-bag. Two equal bags on a balance: air 1.00, an unknown gas 1.52."""

import math

from _s15 import GREY, page
from _s15_04 import words

from chb.figlib import FULL, figure, tint

AIR, GAS = 1.00, 1.52
assert round(GAS * 28.97, 1) == 44.0


def bag_of_gas(c, x, y, words_in):
    """A round bag that hangs from the point (x, y)."""
    c.segment((x, y), (x, y - 0.45), width=0.8)
    c.circle((x, y - 1.45), 1.0, width=1.0, fill=tint(GREY, 0.92))
    c.path([(x - 0.14, y - 0.3), (x + 0.14, y - 0.3), (x + 0.07, y - 0.47), (x - 0.07, y - 0.47)], closed=True, width=0.8, fill=tint("ink", 0.6))
    words(c, x, y - 1.24, words_in)


@figure("s15-04-problem-gas-in-a-bag", size=(0.8 * FULL, 1.9), kind="drawing",
        alt="A balance with a beam that leans to the right. On the left hangs a bag with the words air, 1.00. On the right hangs a bag of the same size with the words gas, 1.52.")
def balance(c):
    page(c, 0.8 * FULL, 1.9)
    x, y, arm, lean = 5.38, 4.1, 3.0, math.radians(8)
    left, right = (x - arm * math.cos(lean), y + arm * math.sin(lean)), (x + arm * math.cos(lean), y - arm * math.sin(lean))
    c.path([(x - 1.1, 0.35), (x + 1.1, 0.35), (x + 0.95, 0.6), (x - 0.95, 0.6)], closed=True, width=0.9, fill=tint("ink", 0.8))
    c.segment((x, 0.6), (x, y), width=2.2)
    c.segment(left, right, width=2.2)
    c.circle((x, y), 0.1, fill="ink", width=0.5)
    bag_of_gas(c, *left, ["air", f"{AIR:.2f}"])
    bag_of_gas(c, *right, ["gas", f"{GAS:.2f}"])
