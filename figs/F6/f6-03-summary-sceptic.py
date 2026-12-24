"""F6, Chapter 3, fig:scp-summary. Four claims of the chapter: the test, the doubt that remains, and the next thing to weigh or to look at."""

from _f6_03 import FULL, GREY, SLIP, TODAY, W, canvas, card, figure, mid, say

HEAD = ("the claim", "the test", "the doubt that remains", "what to look at next")
ROWS = ((["Fire shows the", "parts of a body."], ["one wood in", "two fires"], ["Was it in the wood", "or made by the fire?"], ["all that comes out,", "the smoke too"]),
        (["There are three", "principles."], ["many bodies, and", "count the parts"], ["gold gives none,", "blood gives five"], ["the parts of", "the parts"]),
        (["A tree is made", "of water only."], ["weigh the tree", "and the earth"], ["What else was", "near the tree?"], ["the water and", "the air"]),
        (["This liquid is", "an acid."], ["the colour of", "a dye"], ["Which acid, and", "how much?"], ["a second and", "different test"]))


@figure("f6-03-summary-sceptic", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A plan with four rows. Fire shows the parts: one wood in two fires; was it in the wood or made by the fire; catch all that comes out. Three principles: count the parts; gold gives none, blood five; the parts of the parts. "
            "A tree is made of water only: weigh tree and earth; what else was near; the water and the air. This liquid is an acid: the colour of a dye; which acid, how much; a second and different test.")
def plan(c):
    canvas(c, FULL, 2.55)
    step = (W - 0.1) / 4
    colours = (GREY, "#1D4ED8", SLIP, TODAY)
    for j, words in enumerate(HEAD):
        x = 0.05 + step * (j + 0.5)
        say(c, x, 6.15, r"\textbf{" + words + "}", color=colours[j])
        for k, row in enumerate(ROWS):
            y = 5.2 - 1.5 * k
            card(c, x - step / 2 + 0.07, y - 0.65, x + step / 2 - 0.07, y + 0.65, colours[j], 0.93)
            mid(c, x, y, row[j])
