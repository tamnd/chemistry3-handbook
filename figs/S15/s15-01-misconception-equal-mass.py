"""S15, Chapter 1, fig:gra-equal-mass. Two bags with 30 g of coins, closed and open."""

from _s15 import MARK, ONE, TWO, bag, coin, page, pocket_scale

from chb.figlib import WIDE, figure

assert 15 * 2 == 6 * 5 == 30


@figure("s15-01-misconception-equal-mass", size=(WIDE, 2.7), kind="drawing",
        alt="Above: two closed bags on two scales, and both scales show 30 g. Below, the same bags opened: fifteen small coins of 2 g on the left, six large coins of 5 g on the right.")
def open_them(c):
    page(c, WIDE, 2.7)
    for x, colour, n, per, r, words in ((2.8, ONE, 15, 8, 0.23, "15 coins of 2 g"), (8.0, TWO, 6, 3, 0.34, "6 coins of 5 g")):
        top = pocket_scale(c, x, 3.4, "30 g", 2.5)
        bag(c, x, top, 1.9, 2.3, colour)
        step = 2.25 * r
        for k in range(n):
            row, place = divmod(k, per)
            m = min(per, n - per * row)
            coin(c, x + step * (place - (m - 1) / 2), 1.95 - step * row, r, colour)
        c.text((x, 0.4), words)
        c.arrow((x, 3.25), (x, 2.45), color=MARK, width=1.0)
    c.text((5.4, 5.0), "closed", color="mutedtext")
    c.text((5.4, 1.6), "open", color="mutedtext")
