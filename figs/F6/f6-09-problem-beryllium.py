"""F6, Chapter 9, fig:crd-beryllium. The first cards of the table, and the two cards that beryllium can have. The formulas are given, the weights are asked."""

from _f6_09 import GREY, SOURCE, box, card, ch, figure, page, say

WIDTH = 0.95 * 5.3
ROW = ("Li", "B", "C", "N", "O", "F")


@figure("f6-09-problem-beryllium", size=(WIDTH, 1.6), aspect="auto", kind="periodic-table",
        alt="A row of six cards with spaces between them: lithium 7, boron 11, carbon 12, nitrogen 14, oxygen 16, fluorine 19. Below them two cards for beryllium with a question mark in place of the weight, one with the oxide BeO and one with the oxide Be2O3.")
def beryllium(c):
    page(c, WIDTH, 1.6)
    for j, s in enumerate(ROW):
        card(c, 0.85 + 2.2 * j, 3.35, s, color=GREY)
    for x, oxide in ((3.4, "BeO"), (7.35, "Be2O3")):
        box(c, x, 0.15, x + 2.0, 1.75, SOURCE, "white", 1.4)
        say(c, x + 1.0, 1.42, r"\textbf{Be}", size="small")
        say(c, x + 1.0, 0.95, "?", color=SOURCE)
        say(c, x + 1.0, 0.48, ch(oxide))
    say(c, 0.2, 0.95, "which one?", pos="right", color=GREY)
