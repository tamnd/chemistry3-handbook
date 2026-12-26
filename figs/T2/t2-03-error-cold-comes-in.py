"""T2, Chapter 3, fig:cdc-error-cold-comes-in. A window: cold that comes in, crossed out, and heat that goes out."""

from _t2_03 import BACK, BRICK, COLD, FULL, GREY, HEAT, WATER, cross, figure, flux, goes, hook, page, rect, words


def house(c, x, y):
    """A wall with a window, the room on the left and the street on the right."""
    rect(c, x, y, x + 2.5, y + 3.6, colour=None, fill=HEAT, k=0.93, width=0, layer=BACK)
    rect(c, x + 2.7, y, x + 5.2, y + 3.6, colour=None, fill=COLD, k=0.88, width=0, layer=BACK)
    for a, b in ((0, 0.8), (2.8, 3.6)):
        rect(c, x + 2.45, y + a, x + 2.75, y + b, colour=BRICK, fill=BRICK, k=0.5, width=0.9)
    rect(c, x + 2.55, y + 0.8, x + 2.65, y + 2.8, colour=GREY, fill=WATER, k=0.6, width=0.7)
    words(c, x + 0.65, y + 3.25, "room")
    words(c, x + 4.5, y + 3.25, "street")


@figure("t2-03-error-cold-comes-in", size=(FULL, 2.6), kind="mechanism",
        alt="Two pictures of a window between a warm room and a cold street. On the left an arrow with the word cold goes into the room, and the picture has a cross. On the right a wavy "
            "arrow of heat goes out of the room, and the picture has a hook.")
def views(c):
    page(c, FULL, 2.6)
    house(c, 0.7, 1.5)
    c.arrow((5.2, 3.3), (1.6, 3.3), color=COLD, width=2.0)
    words(c, 1.6, 3.75, "cold?", colour=COLD)
    cross(c, 3.3, 5.75, r=0.25)
    house(c, 7.6, 1.5)
    flux(c, (8.3, 3.3), (12.1, 3.3), "heat", width=1.8)
    words(c, 8.6, 3.75, "heat", colour=HEAT)
    hook(c, 10.2, 5.75, r=0.25)
    words(c, 3.3, 0.8, "There is no stream of cold.")
    words(c, 10.2, 0.8, "Heat goes to the colder side.")
