"""F6, Chapter 14, fig:wim-check-hands. Three chairs, author, thanks, giver, and the cards of the check question."""

from _f6_14 import FULL, GREY, SOURCE, bold, box, chair, figure, page, say


@figure("f6-14-check-hands", size=(FULL, 1.65), aspect="auto", kind="drawing",
        alt="Three empty chairs with the words author, helper with thanks, giver of material. On the right four cards: a, lends a rare ore; b, idea, instrument, numbers; c, runs the furnace; d, never leave out.")
def check(c):
    page(c, FULL, 1.65)
    for x, w in ((1.2, ["author"]), (3.6, ["helper", "with thanks"]), (6.0, ["giver of", "material"])):
        chair(c, x, 1.2, 1.25)
        say(c, x, 0.8, w)
    for k, (letter, words) in enumerate((("a", "lends a rare ore"), ("b", "idea, instrument, numbers"), ("c", "runs the furnace for three weeks"), ("d", "must never be left out"))):
        y = 3.6 - 0.9 * k
        box(c, 7.7, y - 0.3, 13.3, y + 0.3, SOURCE if k < 3 else GREY, "white")
        say(c, 7.95, y, bold(letter) + "  " + words, pos="right")
