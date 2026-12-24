"""T1, Chapter 2, the problem of the juice. A label made for this book. Two of its numbers are wrong on purpose."""

from _t1 import page, words
from _t1_02 import card

from chb.figlib import WIDE, figure

H = 2.3
PER_100 = 10.4
ROWS = (("in 100 mL", "10.4 g"), ("in a glass of 250 mL", "21 g"), ("in the bottle, 1.5 L", "156 g"))
assert (round(2.5 * PER_100), round(15 * PER_100)) == (26, 156)


@figure("t1-02-problem-label-of-a-juice", size=(WIDE, H), kind="drawing",
        alt="The label of a drink. 60 percent fruit. Sugar: 10.4 grams in 100 millilitres, 21 grams in a glass of 250 millilitres, 156 grams in the bottle of 1.5 litres. Water: 92 percent of the mass.")
def way(c):
    page(c, WIDE, H)
    card(c, 0.8, 0.2, 10.0, 5.65)
    words(c, 5.4, 5.1, "60 percent fruit", size="large")
    c.segment((1.2, 4.65), (9.6, 4.65), width=1.0)
    words(c, 1.3, 4.15, "Sugar", pos="right")
    for k, (n, v) in enumerate(ROWS):
        words(c, 1.9, 3.45 - 0.7 * k, n, pos="right")
        words(c, 9.4, 3.45 - 0.7 * k, v, pos="left")
    c.segment((1.2, 1.5), (9.6, 1.5), width=1.0)
    words(c, 1.3, 0.9, "Water", pos="right")
    words(c, 9.4, 0.9, "92 percent of the mass", pos="left")
