"""S15, Chapter 1, fig:gra-same-mass-two-bags. Two bags of 1 kg with coins of 2 g and of 5 g."""

from _s15 import MARK, ONE, TWO, bag, coin, page, pocket_scale

from chb.figlib import WIDE, figure

assert 1000 / 2 == 500 and 1000 / 5 == 200


@figure("s15-01-same-mass-two-bags", size=(WIDE, 2.05), kind="drawing",
        alt="Two bags of equal mass. Each scale shows 1000 g. The left bag has 500 coins of 2 g, and the right bag has 200 coins of 5 g.")
def two(c):
    page(c, WIDE, 2.05)
    for x, colour, r, one, number, sums in ((2.6, ONE, 0.27, "2 g", "500 coins", "1000 / 2 = 500"), (8.2, TWO, 0.38, "5 g", "200 coins", "1000 / 5 = 200")):
        top = pocket_scale(c, x, 0.95, "1000 g", 3.0)
        bag(c, x, top, 2.6, 2.7, colour)
        c.label((x, 0.45), sums, pos="center", color=MARK)
        c.text((x, top + 1.0), number)
        coin(c, x + 1.95, top + 0.55, r, colour)
        c.text((x + 1.95, top + 1.2), one)
