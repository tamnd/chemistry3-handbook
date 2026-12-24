"""F6, Chapter 9, fig:crd-cards-sheet-2. Half of the cards to copy and cut, from data/F6/cards-1869."""

from _f6_09 import CARDS, FULL, cut_sheet, figure, page


@figure("f6-09-lab-cards-sheet-2", size=(FULL, 3.55), aspect="auto", kind="periodic-table",
        alt="The other 31 cards of the game, from rubidium 85.4 to bismuth 210, in rows of eight with dashed lines between them. Each card has the symbol, the weight of 1869, the highest oxide, the number of hydrogen atoms where there is one, and one or two words.")
def cards(c):
    page(c, FULL, 3.55)
    cut_sheet(c, CARDS[32:])
