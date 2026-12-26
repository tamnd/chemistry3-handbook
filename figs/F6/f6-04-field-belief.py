"""F6, Chapter 4, fig:phg-field. The strip of the volume with the fourth field in colour."""

from _f6_04 import FULL, GREY, SOURCE, W, figure, page, say, strip


@figure("f6-04-field-belief", size=(FULL, 1.65), aspect="auto", kind="map",
        alt="Two rows of seven fields, one for each chapter, each with a date and a word. The fourth one, 1772, belief, is in "
            "colour. Before it stand evidence, name and page; after it person, number, argument, count, order, money, doubt, "
            "decision, test and room.")
def field_belief(c):
    page(c, FULL, 1.65)
    at = strip(c, 0.05, W - 0.05, 3.3, 4)
    x, y = at[4]
    say(c, x + 0.25, 3.9, "you are here", pos="right", color=SOURCE)
    c.path([(x + 0.15, 3.9), (x, 3.9), (x, 3.36)], color=SOURCE, width=1.4, arrow="->")
    say(c, W - 0.1, 0.4, "one date and one word for each chapter", pos="left", color=GREY)
