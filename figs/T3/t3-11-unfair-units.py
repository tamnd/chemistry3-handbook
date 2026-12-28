"""T3, Chapter 11, fig:fpr-unfair. Four pairs with a fault in the unit, and what would mend it."""

from _t3 import GREY, MASS, WRONG, cross, page, words
from _t3_11 import PAPER, bag, mug

from chb.figlib import figure


@figure("t3-11-unfair-units", size=(5.3, 3.5), kind="drawing",
        alt="Four boxes with a small red cross each. One bag against one bag: count the things that go in. One kilogram against one kilogram, 123 thin bags against 5 and a half cotton bags: count the bags that one needs. Making one bag against one trip: divide by the trips. An open cup against a cup with a lid: say if the lid is needed.")
def fig(c):
    page(c, 5.3, 3.5)
    boxes = ((0.2, 4.6, "bag against bag", "count what goes in"), (6.85, 4.6, "kilogram against kilogram", "count the bags one needs"),
             (0.2, 0.2, "a life against one trip", "divide by the trips"), (6.85, 0.2, "open cup against closed cup", "is the lid needed?"))
    for x, y, t, mend in boxes:
        c.rounded_rect(x, y, x + 6.4, y + 4.15, 0.15, color=GREY, width=0.8)
        words(c, x + 3.0, y + 3.75, t)
        cross(c, x + 6.05, y + 3.75, r=0.14)
        words(c, x + 3.2, y + 0.35, mend, colour="mutedtext")
    bag(c, 1.9, 6.65, 0.62)
    bag(c, 4.9, 6.75, 0.85, colour=PAPER, k=0.6)
    words(c, 3.35, 6.6, ["5.88", "or 10.59", "things"])
    bag(c, 8.3, 6.85, 0.5)
    words(c, 8.3, 5.7, "123 bags")
    bag(c, 11.7, 6.95, 0.75, colour=PAPER, k=0.6)
    words(c, 11.7, 5.7, "5.5 bags")
    bag(c, 1.9, 2.35, 0.85, colour=PAPER, k=0.6)
    words(c, 1.9, 1.05, "years")
    bag(c, 4.9, 2.35, 0.62)
    words(c, 4.9, 1.05, "one way home")
    mug(c, 8.5, 2.1, 1.3, handle=False)
    mug(c, 11.6, 2.1, 1.3, handle=False)
    c.polygon([(10.85, 2.82), (12.35, 2.82), (12.2, 3.1), (11.0, 3.1)], fill=MASS, color=MASS, width=0.8)
