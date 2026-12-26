"""F6, Chapter 7, fig:krl-field. The strip of the volume with the seventh field in colour."""

from _f6_07 import FULL, GREY, SOURCE, W, figure, page, say, strip


@figure("f6-07-field-argument", size=(FULL, 1.65), aspect="auto", kind="map",
        alt="Two rows of seven fields, one for each chapter, each with a date and a word. The seventh one, 1860, argument, is in "
            "colour. Before it stand evidence, name, page, belief, person and number; after it count, order, money, doubt, "
            "decision, test and room.")
def field_argument(c):
    page(c, FULL, 1.65)
    at = strip(c, 0.05, W - 0.05, 3.3, 7)
    x, y = at[7]
    say(c, x - 0.25, 3.9, "you are here", pos="left", color=SOURCE)
    c.path([(x - 0.15, 3.9), (x, 3.9), (x, 3.36)], color=SOURCE, width=1.4, arrow="->")
    say(c, W - 0.1, 0.4, "one date and one word for each chapter", pos="left", color=GREY)
