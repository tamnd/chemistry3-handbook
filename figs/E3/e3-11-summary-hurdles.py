"""E3, Chapter 11, fig:hur-summary. Each hurdle, what it does, an example and what it leaves."""

from _e3_11 import ACID, COLD, FULL, GREY, HEAT, SUGAR, figure, grid, hurdle, page


@figure("e3-11-summary-hurdles", size=(FULL, 3.35), aspect="auto", kind="drawing",
        alt="A table with five hurdles. Heat leaves a tenth after each D, as in milk, and leaves spores. Cold slows all reactions, as in "
            "a refrigerator, and leaves all cells. Little free water, as in honey, leaves spores and some moulds. Acid gets into the cell, "
            "as in pickles, and leaves microbes that stand it. A tight pack keeps new guests and air out and leaves those that hate air.")
def summary(c):
    page(c, FULL, 3.35)
    rows = (("heat", HEAT, ["a tenth is left", "after each $D$"], ["milk"], ["tough spores"]),
            ("cold", COLD, ["slows reactions", "and growth"], ["peas, fish"], ["all that were there"]),
            ("little water", SUGAR, ["the cell cannot", "keep its water"], ["honey, jam"], ["spores, some moulds"]),
            ("acid", ACID, ["gets in unsplit,", "splits inside"], ["pickles"], ["those that stand it"]),
            ("a tight pack", GREY, ["no new guests,", "no air"], ["nuts"], ["those that hate air"]))
    w = [2.75, 1.0, 3.5, 2.6, 3.4]

    def post(color):
        return lambda x, y: hurdle(c, x, y - 0.38, 0.75, 0.62, color)
    grid(c, 0.12, 8.35, ["the hurdle", "", "what it does", "in the shop", "what it leaves"], w,
         [[[n], post(color), a, b, d] for n, color, a, b, d in rows], [1.42] * 5)
