"""T1, Chapter 2, Section 7. Two jugs of syrup poured together: the grams add up, the percentages do not."""

from _t1 import BACK, FILL, GREY, SUGAR, page, tint, words
from _t1_02 import card, cross

from chb.figlib import FULL, figure

H = 2.6
A, B = 100, 200                           # g of sugar in 1000 g each
assert 100 * (A + B) / 2000 == 15
WATERY = "#1F6FB8"


def glass(c, x, y, w, h, sugar):
    """A straight jug. Its sugar lies at the bottom, as if it could be parted: `sugar` is its share of the height."""
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color=None, fill=tint(WATERY, 0.78), layer=BACK)
    c.path([(x, y), (x + w, y), (x + w, y + sugar * h), (x, y + sugar * h)], closed=True, color=SUGAR, width=0.8, fill=tint(SUGAR, 0.4), layer=FILL)
    c.path([(x, y + h + 0.3), (x, y), (x + w, y), (x + w, y + h + 0.3)], width=1.2)


@figure("t1-02-error-adds-percent", size=(FULL, H), kind="drawing",
        alt="Left, in a small panel and crossed out: 10 percent plus 20 percent is 30 percent. Right: a jug of 1 kilogram with 100 grams of sugar at its bottom, plus a jug of 1 kilogram with 200 grams, gives a jug twice as wide with 2 kilograms and 300 grams of sugar, which is 15 percent. The layer of sugar in the wide jug is as high as the mean of the two.")
def way(c):
    page(c, FULL, H)
    card(c, 0.2, 1.9, 3.3, 4.7)
    words(c, 1.75, 3.3, ["10 percent", "+ 20 percent", "= 30 percent"], colour=GREY)
    cross(c, 0.35, 2.05, 3.15, 4.55)
    y, h = 1.9, 3.4
    for x, w, s, t, pc in ((4.2, 1.6, 0.10, "100 g in 1 kg", "10 percent"), (7.0, 1.6, 0.20, "200 g in 1 kg", "20 percent"), (9.95, 3.2, 0.15, "300 g in 2 kg", "15 percent")):
        glass(c, x, y, w, h, s)
        words(c, x + w / 2, 1.4, t)
        words(c, x + w / 2, 0.85, pc)
    words(c, 6.4, 3.4, "+", size="large")
    words(c, 9.28, 3.4, "=", size="large")
    words(c, 11.55, y + 0.255, "sugar")
    words(c, 11.55, 4.0, "water")
    words(c, 7.9, 0.28, "sugar drawn as a layer, to compare it with the whole", colour="mutedtext")
