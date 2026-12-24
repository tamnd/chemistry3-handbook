"""S15, Chapter 1, fig:gra-coins-in-a-bag. A closed bag of equal coins on a scale, and one coin beside it."""

from _s15 import COUNTS, GREY, ONE, bag, coin, page, pocket_scale

from chb.figlib import WIDE, figure

assert round((1519 - 15) / 7.52) == 200 and round(1519 / 7.52) == 202


@figure("s15-01-coins-in-a-bag", size=(WIDE, 2.15), kind="drawing",
        alt="A tied bag on a scale that shows 1519 g, an empty bag on a scale that shows 15 g, and one coin on a scale that shows 7.52 g. Below: 1519 minus 15 is "
            "1504, and 1504 divided by 7.52 is 200 coins.")
def closed_bag(c):
    page(c, WIDE, 2.15)
    top = pocket_scale(c, 2.0, 1.25, "1519 g", 3.0)
    bag(c, 2.0, top, 2.5, 2.9, ONE)
    c.text((2.0, 3.0), "?", size="large")
    top = pocket_scale(c, 5.6, 1.25, "15 g", 2.6)
    bag(c, 5.6, top, 1.5, 1.7, GREY, open_top=True)
    c.text((5.6, 4.2), "empty bag", color="mutedtext")
    top = pocket_scale(c, 9.1, 1.25, "7.52 g", 2.6)
    c.rounded_rect(8.65, top, 9.55, top + 0.16, 0.04, width=0.6, fill="white", color=ONE)
    coin(c, 9.1, top + 0.95, 0.5)
    c.text((9.1, 4.2), "one coin", color="mutedtext")
    c.label((5.4, 0.45), r"1519 - 15 = 1504\ \text{g} \qquad 1504 / 7.52 = 200\ \text{coins}", pos="center", color=COUNTS)
