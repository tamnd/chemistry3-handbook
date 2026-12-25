"""F6, Chapter 12, fig:brd-people-of-ammonia. Six chairs around one process, one of them without a name."""

from _f6_12 import FULL, GREY, SOURCE, WOOD, W, chair, figure, page, say

WHO = (("Haber", "the question", SOURCE), ("Le Rossignol", "the apparatus", WOOD), ("Mittasch", "with his group: the tests", WOOD), ("Bosch", "the works", SOURCE), ("BASF", "the money", WOOD), ("", "no name", GREY))


@figure("f6-12-people-of-the-ammonia", size=(FULL, 1.5), aspect="auto", kind="story",
        alt="Six empty chairs in a row, each with a card. Haber: the question. Le Rossignol: the apparatus. Mittasch and his group: the tests. Bosch: the works. BASF: the money. The last chair is grey and its card is empty: no name. The chairs of Haber and Bosch are blue.")
def people(c):
    page(c, FULL, 1.5)
    for k, (name, words, colour) in enumerate(WHO):
        x = (k + 0.5) * W / 6
        chair(c, x, 1.15, 0.95, colour, name or "~")
        say(c, x, 0.72, ["with his group:", "the tests"] if ":" in words else words, color=GREY if colour == GREY else "ink")
