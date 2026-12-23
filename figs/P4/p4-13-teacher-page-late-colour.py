"""P4, Chapter 13, fig:jum-teacher-page-late-colour. What a class sees in three moments, with the colours of bromothymol blue."""

from _p4_13 import FULL, UNDER, page, tint

from chb.figlib import figure

COLOURS = "real"                                       # the liquid has the colours of the indicator in base and in acid
BLUE, YELLOW = "#2C5FA8", "#D9B21C"


def glass(c, x, y, colour):
    c.polygon([(x - 0.62, y + 1.35), (x - 0.5, y), (x + 0.5, y), (x + 0.62, y + 1.35)], fill=tint(colour, 0.25), color=None, layer=UNDER)
    c.path([(x - 0.68, y + 1.95), (x - 0.5, y), (x + 0.5, y), (x + 0.68, y + 1.95)], width=1.2)


@figure("p4-13-teacher-page-late-colour", size=(FULL, 2.9), kind="drawing",
        alt="Two rows of three glasses. Upper row, a thin acid: blue before, yellow just after pouring, yellow later. Lower row, carbonated water: blue before, still blue just after pouring, yellow later.")
def seen(c):
    page(c, FULL, 2.9)
    for x, words in ((5.4, "before"), (8.5, "just after pouring"), (11.6, "some seconds later")):
        c.text((x, 6.95), words, pos="center", color="muted")
    for y, name, colours in ((4.1, "a thin acid", (BLUE, YELLOW, YELLOW)), (0.8, "carbonated water", (BLUE, BLUE, YELLOW))):
        c.text((3.7, y + 0.95), name, pos="left", gap=0)
        for x, colour in zip((5.4, 8.5, 11.6), colours, strict=True):
            glass(c, x, y, colour)
            c.text((x, y - 0.35), "blue" if colour == BLUE else "yellow", pos="center")
