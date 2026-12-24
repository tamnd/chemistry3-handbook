"""T1, Chapter 2, the opening. Two answers to the same tanker."""

from _t1 import GREY, WATER, page, words
from _t1_02 import card

from chb.figlib import FULL, figure

H = 1.6
SPOONS = 20_000 * 1000 // 5
assert SPOONS == 4_000_000


@figure("t1-02-two-slips", size=(FULL, H), kind="drawing",
        alt="Two slips of paper. The left one says four million spoons, and under it: it counts. The right one says about two days, and under it: it flows.")
def way(c):
    page(c, FULL, H)
    for x, big, unit, small in ((0.9, "4 million", "spoons", "It counts."), (7.4, "about 2", "days", "It flows.")):
        card(c, x, 1.0, x + 5.1, 3.75, None, GREY, 0.95)
        words(c, x + 2.55, 2.85, big, size="Large")
        words(c, x + 2.55, 2.1, unit, size="large", colour=WATER)
        c.segment((x + 1.6, 1.78), (x + 3.5, 1.78), color=WATER, width=1.4)
        words(c, x + 2.55, 1.38, small, colour="mutedtext")
    words(c, 6.73, 0.45, "The same tank, two questions.", colour="mutedtext")
