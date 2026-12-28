"""T3, Chapter 3, fig:cta-history. Two questions from two years."""

from _t3 import GONE, GREY, MASS, heap, page, says, tint, words
from _t3_03 import split

from chb.figlib import figure


@figure("t3-03-history-1991-1992", size=(5.3, 2.7), kind="story",
        alt="Two cards side by side. 1991, Barry Trost, in a journal for all sciences: how many of the atoms find a place in the product? Below it a bar that is cut in two. 1992, Roger Sheldon, from industry: how many kilograms of waste come with one kilogram? Below it a square with a heap.")
def story(c):
    page(c, 5.3, 2.7)
    for x, year, who, ask in ((3.45, "1991", "Barry Trost", ["How many of the atoms", "find a place in the product?"]), (10.0, "1992", "Roger Sheldon", ["How many kilograms of waste", "come with one kilogram?"])):
        c.rounded_rect(x - 3.1, 0.95, x + 3.1, 6.5, 0.12, color=GREY, width=0.8, fill=tint(GREY, 0.96))
        words(c, x, 6.05, year, size="large")
        words(c, x, 5.5, who, colour="mutedtext")
        words(c, x, 4.45, ask, line=0.48)
    split(c, 1.2, 2.1, 4.5, 0.7, 0.55)
    words(c, 1.2 + 4.5 * 0.55 / 2, 1.65, "product", colour=MASS)
    words(c, 1.2 + 4.5 * 0.775, 1.65, "leaves", colour=GONE)
    heap(c, 10.6, 1.65, 10, 1, 0.42)
    c.polygon([(8.4, 1.65), (8.82, 1.65), (8.82, 2.07), (8.4, 2.07)], fill=tint(MASS, 0.55), color=MASS, width=0.7)
    says(c, 13.2, 0.35, "our drawing")
