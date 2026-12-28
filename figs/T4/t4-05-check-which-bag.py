"""T4, Chapter 5: three bags with prices"""

from _t4_05 import bag, figure, FULL, LEAF, NITROGEN, page, PHOSPHORUS, words

H = 2.0


@figure("t4-05-check-which-bag", size=(FULL, H), kind="drawing",
        alt="Three bags of 50 kg. A has 46-0-0 and costs 25 euros, B has 27-0-0 and costs 20, C has 15-15-15 and costs 30. The prices are invented.")
def f(c):
    page(c, FULL, H)
    for x, name, label, price, ink in ((2.4, "A", "46-0-0", 25, NITROGEN), (6.8, "B", "27-0-0", 20, LEAF), (11.2, "C", "15-15-15", 30, PHOSPHORUS)):
        bag(c, x, 0.9, 2.7, 3.3, [label, "50 kg"], ink=ink, title=name)
        words(c, x, 0.45, f"{price} euros")
    words(c, 0.3, 4.75, "which nitrogen is the cheapest?", pos="right", colour="mutedtext")
    words(c, 13.4, 4.75, "invented prices", pos="left", colour="mutedtext")
