"""F6, Chapter 14, fig:wim-two-reasons. One silence, two roads to it, and the question that decides between them."""

from _f6_14 import CREAM, FULL, GREY, SOURCE, TODAY, WOOD, arrow, bold, box, figure, page, say, tint


@figure("f6-14-silence-has-two-reasons", size=(FULL, 1.75), aspect="auto", kind="story",
        alt="On the left a list with an empty line. From it goes an arrow to the question: if it had been so, would this source have told us? Yes leads to: the silence speaks, nobody was there. No leads to: the silence says nothing, perhaps somebody was there and nobody wrote it down.")
def silence(c):
    page(c, FULL, 1.75)
    box(c, 0.1, 1.0, 2.4, 3.6, WOOD, CREAM, 1.2)
    say(c, 1.25, 3.25, "a list", color=GREY)
    for k in range(4):
        y = 2.75 - 0.42 * k
        if k == 2:
            box(c, 0.35, y - 0.16, 2.15, y + 0.16, GREY, "white", 1.0, "dashed", 0.03)
        else:
            c.segment((0.4, y), (2.1, y), color=GREY, width=1.6)
    arrow(c, (2.5, 2.3), (3.2, 2.3))
    box(c, 3.3, 1.45, 7.7, 3.15, SOURCE, tint(SOURCE, 0.9), 1.6)
    say(c, 5.5, 2.75, [bold("If it had been so,"), bold("would this source"), bold("have told us?")], color=SOURCE)
    for y, word, lines, colour in ((3.45, "yes", ["The silence speaks:", "nobody was there."], TODAY), (1.1, "no", ["The silence says nothing. Perhaps", "somebody was there, and", "nobody wrote it down."], GREY)):
        arrow(c, (7.8, 2.3 + (0.45 if word == "yes" else -0.45)), (8.95, y), colour, 1.6)
        say(c, 8.2, 3.4 if word == "yes" else 1.15, bold(word), color=colour)
        say(c, 9.1, y + 0.21 * (len(lines) - 1), lines, pos="right")
