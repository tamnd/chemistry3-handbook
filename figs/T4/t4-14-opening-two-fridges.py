"""T4, Chapter 14, fig:rtk-opening-two-fridges. Two kitchens: a leaflet on one fridge, and on the other one only a newspaper of the day after."""

from _t4_14 import FULL, GREY, MASS, RIGHT, WRONG, figure, fridge, page, paper, row, words


@figure("t4-14-opening-two-fridges", size=(FULL, 3.0), kind="drawing",
        alt="Two fridges. On the left one hangs a leaflet with three lines: what the siren means, what is stored here, whom to ask. The right one is empty. Beside it lies a newspaper of the day after with the headline: what was in the tank?")
def views(c):
    page(c, FULL, 3.0)
    row(c, 0.3, 13.3, 0.75, "ink")
    fridge(c, 2.2, 0.75, 3.4, 5.9)
    paper(c, 0.95, 3.0, 3.75, 6.15, MASS, "Your neighbour")
    for i, (mark, line) in enumerate((("siren", "what it means"), ("tank", "what is in it"), ("phone", "whom to ask"))):
        words(c, 1.05, 5.1 - 0.75 * i, mark, pos="right", colour=MASS)
        words(c, 1.05, 4.8 - 0.75 * i, line, pos="right", colour="mutedtext")
    fridge(c, 8.0, 0.75, 3.4, 5.9)
    paper(c, 10.2, 2.4, 13.2, 5.6, GREY, "The day after")
    words(c, 11.7, 4.45, ["What was", "in the tank?"])
    for i in range(3):
        row(c, 10.5, 12.9, 3.6 - 0.35 * i)
    words(c, 5.3, 5.6, ["told", "before"], colour=RIGHT)
    words(c, 11.7, 1.7, ["told", "after"], colour=WRONG)
    words(c, 2.2, 0.35, "the first family")
    words(c, 8.0, 0.35, "the second family")
