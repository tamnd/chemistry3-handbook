"""S15, Chapter 1, fig:gra-lab-coins-setup. The home lab with coins in a paper bag. The masses belong to a coin of 5.0 g, a chosen number."""

from _s15 import MARK, ONE, bag, coin, page, pile, pocket_scale

from chb.figlib import FULL, figure

ONE_COIN, EMPTY, HIDDEN = 5.00, 6.10, 13
assert round(ONE_COIN * 10, 2) == 50.0 and round(EMPTY + HIDDEN * ONE_COIN, 2) == 71.10


@figure("s15-01-lab-coins-setup", size=(FULL, 2.35), kind="apparatus",
        alt="Left: ten coins in two piles on a pocket scale that shows 50.00 g, and the words: divide by 10. Right: a closed paper bag on the scale, which shows 71.10 g; beside it the empty bag had 6.10 g, and a question mark for the number of coins.")
def setup(c):
    page(c, FULL, 2.35)
    top = pocket_scale(c, 2.2, 1.3, "50.00 g", 2.9)
    pile(c, 1.75, top, 5, 0.8, 0.2, ONE)
    pile(c, 2.65, top, 5, 0.8, 0.2, ONE)
    c.text((2.2, 4.2), "ten coins")
    c.text((2.2, 0.75), "one coin: 5.00 g", color=MARK)
    coin(c, 4.45, 2.5, 0.36, ONE)
    c.text((4.45, 3.1), "one", size="footnotesize", color="mutedtext")
    c.segment((5.6, 0.5), (5.6, 5.5), color="light", width=0.8)
    top = pocket_scale(c, 8.0, 1.3, "71.10 g", 2.9)
    bag(c, 8.0, top, 2.0, 2.5, ONE)
    c.text((8.0, top + 0.95), "?", size="large")
    c.text((8.0, 5.3), "bag with hidden coins")
    c.text((8.0, 0.75), "the mass of coins and bag", size="footnotesize", color="mutedtext")
    top = pocket_scale(c, 11.8, 1.3, "6.10 g", 2.5)
    bag(c, 11.8, top, 1.5, 1.7, "#6B7280", open_top=True)
    c.text((11.8, 4.3), "empty bag")
    c.text((11.8, 0.75), "take this away", size="footnotesize", color="mutedtext")
