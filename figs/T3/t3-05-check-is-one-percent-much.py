"""T3, Chapter 5, fig:cbr-check-percent. Three invented sentences with the words one percent."""

from _t3 import GREY, box, page

from chb.figlib import figure


@figure("t3-05-check-is-one-percent-much", size=(5.3, 1.9), kind="story",
     alt="Three cards. A: we need only 1 mol% of palladium for each filling, and the product has 150 g for a mole. B: we use 1 percent by mass of an iron oxide, and it serves twenty fillings. C: from the 7.1 g of palladium for each kilogram only 1 percent is left in our medicine.")
def percent(c):
    page(c, 5.3, 1.9)
    for i, t in enumerate((["A", "1 mol\\% of palladium,", "used once. The product", "has 150 g for a mole."], ["B", "1 percent by mass", "of an iron oxide,", "for twenty fillings."],
                           ["C", "Of 7.1 g of palladium", "for 1 kg, 1 percent is", "left in our medicine."])):
        box(c, 2.4 + 4.33 * i, 2.4, 4.1, 2.7, t, GREY, line=0.55)
