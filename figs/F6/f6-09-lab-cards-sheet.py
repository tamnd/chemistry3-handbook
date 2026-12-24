"""F6, Chapter 9, fig:crd-cards-sheet. Half of the cards to copy and cut, from data/F6/cards-1869."""

from _f6_09 import CARDS, FULL, cut_sheet, figure, page


@figure("f6-09-lab-cards-sheet", size=(FULL, 3.55), aspect="auto", kind="periodic-table",
        alt="The first 32 cards of the game, from hydrogen 1 to bromine 80, in rows of eight with dashed lines between them. Each card has the symbol, the weight of 1869, the highest oxide, the number of hydrogen atoms where there is one, and one or two words.")
def cards(c):
    page(c, FULL, 3.55)
    cut_sheet(c, CARDS[:32])
