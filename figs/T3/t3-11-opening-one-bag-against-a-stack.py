"""T3, Chapter 11, fig:fpr-opening. A balance with one cotton bag and with the thin bags that weigh the same."""

from _t3 import GREY, MASS, page, says, words
from _t3_11 import BAG, PAPER, bag

from chb.figlib import figure

N = BAG["cotton"][0] / BAG["thin plastic"][0]
assert round(N, 2) == 22.55


@figure("t3-11-opening-one-bag-against-a-stack", size=(5.3, 3.5), kind="drawing",
        alt="A balance that stands level. On the left pan lies one large cotton bag, 183 grams. On the right pan lie 22 small thin plastic bags in three rows and a piece of one more, 8.12 grams each. Both sides weigh the same.")
def fig(c):
    page(c, 5.3, 3.5)
    y = 3.1
    c.segment((3.2, 2.0), (10.2, 2.0), color=GREY, width=2.4)
    c.polygon([(6.3, 0.95), (7.1, 0.95), (6.7, 2.0)], fill=GREY, color=GREY, width=0.8)
    for x, w in ((3.2, 2.3), (10.2, 3.0)):
        c.segment((x, 2.0), (x, y - 0.35), color=GREY, width=1.6)
        c.segment((x - w, y - 0.35), (x + w, y - 0.35), color="ink", width=2.0)
    bag(c, 3.2, 4.85, 2.05, colour=PAPER, k=0.6, width=1.6)
    words(c, 3.2, 4.2, ["1 cotton bag", "183 g"])
    whole, part, s = int(N), N - int(N), 0.42
    for i in range(whole + 1):
        r, k = divmod(i, 8)
        x, yy = 7.7 + 0.715 * k, y + 0.17 + r * 1.2
        if i < whole:
            bag(c, x, yy, s, colour=MASS, k=0.8, width=0.9)
        else:
            bag(c, x, yy - 0.42 + 0.42 * part, s * part, colour=MASS, k=0.8, width=0.9)
    words(c, 10.2, 7.15, ["22 thin plastic bags of 8.12 g", "and a piece of one more"])
    says(c, 13.2, 0.4, "computed from masses in a report of 2011")
