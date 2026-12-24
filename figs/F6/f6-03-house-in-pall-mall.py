"""F6, Chapter 3, fig:scp-house. The people round the laboratory of Boyle, each with the source that tells of them."""

from _f6_03 import FULL, GREY, SLIP, W, WOOD, canvas, card, chair, figure, say

PEOPLE = ((["Lady", "Ranelagh"], ["the Survey of", "London; an"], "encyclopedia", WOOD), (["Robert", "Boyle"], ["his own books;", "a life of 1886"], "", WOOD),
          (["Robert", "Hooke"], ["the Survey of", "London; a life"], "of Boyle", WOOD), (["the", "gardener"], ["his letters,", "printed by"], "Boyle", WOOD),
          (["the countess", "of Orrery"], ["her handwriting", "in the recipe"], "book", WOOD), (["those at", "the pump"], ["the report of", "1672, with"], "no name", SLIP))


@figure("f6-03-house-in-pall-mall", size=(FULL, 2.25), aspect="auto", kind="drawing",
        alt="Six empty chairs with names, and under each name who tells of the person. Lady Ranelagh: the Survey of London and an encyclopedia. Robert Boyle: his own books and a life. Robert Hooke: the Survey of London and a life of Boyle. "
            "The gardener: his letters, printed by Boyle. The Countess of Orrery: her handwriting in the recipe book. The last chair, in another colour, is for those at the pump: the report of 1672, with no name.")
def house(c):
    canvas(c, FULL, 2.25)
    step = W / 6
    for k, (names, told, rest, colour) in enumerate(PEOPLE):
        x = step * (k + 0.5)
        chair(c, x, 3.6, 0.8, colour)
        for i, name in enumerate(names):
            say(c, x, 3.2 - 0.42 * i, r"\textbf{" + name + "}", color=colour if colour == SLIP else "#111827")
        c.segment((x - 0.95, 2.4), (x + 0.95, 2.4), color=GREY, width=0.6)
        say(c, x, 2.0, [*told, rest] if rest else told, color=GREY)
    card(c, 0.1, 0.05, W - 0.1, 0.75)
    say(c, W / 2, 0.4, "Not on any chair: who carried the water, who gathered the violets, who boiled the syrup.")
