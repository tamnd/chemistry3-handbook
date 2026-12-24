"""F6, Chapter 4, fig:phg-sulfur. The chain of Stahl as names only: sulfur, the acid of sulfur, and sulfur again. The figure gives no step, no amount and no condition."""

from _f6_04 import FULL, GREY, INK, SULFUR, card, figure, marks, page, say


@figure("f6-04-sulfur-and-back", size=(FULL, 1.85), aspect="auto", kind="story",
        alt="Three cards in a row: sulfur, the acid, sulfur. Over the first arrow stands: phlogiston goes out. Over the second "
            "arrow stands: phlogiston comes in. A long bow under the cards goes from the last card back to the first, with the "
            "words: the same sulfur.")
def sulfur_and_back(c):
    page(c, FULL, 1.85)
    for x, word, colour in ((1.65, "sulfur", SULFUR), (6.73, "its acid", GREY), (11.8, "sulfur", SULFUR)):
        card(c, x - 1.4, 2.0, x + 1.4, 3.1, colour, k=0.8)
        say(c, x, 2.55, word, size="large")
    for a, b, words in ((3.2, 5.18, ["phlogiston", "goes out"]), (8.28, 10.25, ["phlogiston", "comes in"])):
        c.arrow((a, 2.55), (b, 2.55), color=INK, width=1.7)
        say(c, (a + b) / 2, 3.75, words)
        marks(c, [((a + b) / 2 - 0.4, 2.85), ((a + b) / 2, 2.92), ((a + b) / 2 + 0.4, 2.85)])
    c.path([(11.8, 1.9), (11.8, 1.1), (1.65, 1.1), (1.65, 1.85)], color=GREY, width=1.2, arrow="->", dash="dashed")
    say(c, 6.73, 0.7, "the same sulfur, as often as you like", color=GREY)
