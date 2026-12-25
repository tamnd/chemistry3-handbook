"""F6, Chapter 8, fig:smo-summary. From a shape to a number, to the shelf, and the two answers of unlike weight."""

from _f6_08 import ALL, FULL, GREY, INK, SOURCE, TETRA, arrow, board, bottle, canvas, card, figure, say, solid


@figure("f6-08-summary-shape", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A tetrahedron, then an arrow to a card with the words: count the forms, 1, 1, 1, 1, 1, 2. Then an arrow to a shelf with a bottle. From the shelf two arrows go to two cards. Above: a bottle too few on the shelf, a hint. Below: a bottle that the shape cannot give, the shape is dead.")
def way(c):
    canvas(c, FULL, 2.3)
    solid(c, 1.15, 2.75, 1.0, TETRA, "RBYG", turn=20, tilt=16, r=0.18, edges=ALL)
    say(c, 1.15, 0.9, "a shape")
    arrow(c, (2.2, 2.9), (2.95, 2.9), INK)
    card(c, 3.05, 1.9, 5.15, 3.9, SOURCE, 0.95)
    say(c, 4.1, 3.12, ["count the", "forms"])
    say(c, 4.1, 0.9, "a number")
    arrow(c, (5.25, 2.9), (6.0, 2.9), INK)
    board(c, 6.1, 8.3, 1.95)
    bottle(c, 6.65, 1.95, [], w=0.8, h=1.7)
    bottle(c, 7.75, 1.95, [], w=0.8, h=1.7, there=False)
    say(c, 7.2, 0.9, "the shelf")
    for y, words, colour, k in ((4.35, ["a bottle is missing:", "a hint"], GREY, 0.98), (1.45, ["a bottle is there that the", r"shape cannot give: \textbf{no}"], SOURCE, 0.93)):
        arrow(c, (8.4, 2.9 + (0.25 if y > 3 else -0.25)), (9.15, y), INK)
        card(c, 9.25, y - 0.8, 13.4, y + 0.8, colour, k, 0.7 if y > 3 else 1.6)
        say(c, 11.32, y + 0.21, words)
