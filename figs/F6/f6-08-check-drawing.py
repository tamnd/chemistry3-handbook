"""F6, Chapter 8, fig:smo-check-drawing. Ethene with the circles of 1861, and four sentences about the drawing."""

from _f6_08 import FULL, SOURCE, atom, canvas, card, figure, say, strokes

FOUR = ("(a) Between the carbon atoms there are two bonds.", "(b) The atoms are round.", "(c) The molecule is flat.", "(d) Each carbon atom holds two hydrogen atoms.")


@figure("f6-08-check-drawing", size=(FULL, 1.25), aspect="auto", kind="drawing",
        alt="Two large circles overlap, with two short strokes in the overlap. Each of them touches two small circles. Beside them are four sentences. (a) Between the carbon atoms there are two bonds. (b) The atoms are round. "
            "(c) The molecule is flat. (d) Each carbon atom holds two hydrogen atoms.")
def check(c):
    canvas(c, FULL, 1.25)
    x, y, d = 2.05, 1.6, 0.44
    for s in (-1, 1):
        atom(c, x + s * d, y, "C")
        for v in (-1, 1):
            atom(c, x + s * (d + 0.75 * 0.62), y + v * 0.75 * 0.785, "H")
    strokes(c, x, y, 2)
    for k, words in enumerate(FOUR):
        yy = 2.75 - 0.75 * k
        card(c, 4.3, yy - 0.29, 13.35, yy + 0.29, SOURCE, 0.96, 0.6)
        say(c, 4.5, yy, words, pos="right")
