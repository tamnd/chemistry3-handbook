"""F6, Chapter 1, fig:fcm-field. The strip of the volume with the first field in colour."""

from _f6_01 import FULL, GREY, SOURCE, W, figure, page, say, strip


@figure("f6-01-field-fire", size=(FULL, 1.5), aspect="auto", kind="map",
        alt="Two rows of seven fields, one for each chapter, each with a date and a word. The first one, 3000 BCE, evidence, is in colour. Then come name, "
            "page, belief, person, number, argument, count, order, money, doubt, decision, test and room.")
def field(c):
    page(c, FULL, 1.5)
    at = strip(c, 0.05, W - 0.05, 3.75, 1)
    x, y = at[1]
    c.arrow((x, 0.75), (x, 1.45), color=SOURCE, width=1.4)
    say(c, 0.1, 0.4, "you are here", pos="right", color=SOURCE)
    say(c, W - 0.1, 0.4, "one date and one word for each chapter", pos="left", color=GREY)
