"""F3, Chapter 3, fig:sca-price-of-a-digit. One reading, 100 readings, and what they buy."""

from _f3_03 import MEAN, READ, tint

from chb.figlib import WIDE, figure

A, FULLBAR = 0.27, 3.0
assert 100 ** 0.5 == 10


@figure("f3-03-price-of-a-digit", size=(WIDE, 2.2), kind="drawing",
        alt="On the left one small square, one reading, with a bar for its scatter. On the right a field of ten by ten "
            "squares, 100 readings, with a bar of a tenth of the length for the scatter of their mean.")
def price_of_a_digit(c):
    for x0, side, words, bar in ((0.0, 1, "1 reading", FULLBAR), (5.2, 10, "100 readings", FULLBAR / 10)):
        left = x0 + (FULLBAR - side * A) / 2
        for i in range(side):
            for j in range(side):
                x, y = left + i * A, 1.5 + j * A
                c.polygon([(x, y), (x + A, y), (x + A, y + A), (x, y + A)], fill=tint(READ, 0.55), color=READ, width=0.4)
        c.text((x0 + FULLBAR / 2, 1.12), words)
        mid = x0 + FULLBAR / 2
        c.segment((mid - bar / 2, 0.45), (mid + bar / 2, 0.45), color=MEAN, width=2.2)
        for e in (-1, 1):
            c.segment((mid + e * bar / 2, 0.33), (mid + e * bar / 2, 0.57), color=MEAN, width=1.0)
        c.label((mid, 0.02), "s" if side == 1 else "s/10", pos="center", color=MEAN)
