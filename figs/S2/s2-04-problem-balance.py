"""S2, Chapter 4, fig:boa-problem-balance. Three balances, one is right."""

from _s2 import cards, page
from _s2_04 import balance, cups

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-04-problem-balance", size=(FULL, 1.9), kind="drawing",
        alt="Three balances with a cup of water on the left and a cup of ice on the right. A: the beam is level. B: the side with the water "
            "is down. C: the side with the ice is down.")
def problem_balance(c):
    page(c, FULL, 1.9)
    for a, tilt in zip(cards(c, 1.9, "ABC", 3), (0, -13, 13), strict=True):
        balance(a.sub((0, 0.1), 0.56), tilt, cups, lambda q: cups(q, True), 0.72)
