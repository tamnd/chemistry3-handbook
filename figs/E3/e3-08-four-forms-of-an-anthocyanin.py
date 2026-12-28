"""E3, Chapter 8. The red form and the two ways out of it."""

from _e3_08 import BLUE, FULL, GREY, INK, RED, VIOLET, WATER, YELLOW, bent, figure, lines, page, pigment, swatch, words


@figure("e3-08-four-forms-of-an-anthocyanin", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Four structures of cyanidin with a sugar. Upper left the red form with a charged oxygen atom in the middle ring. "
             "Upper right the form with one hydrogen ion less, violet, then blue. Lower left the form with an OH group on the carbon "
             "atom beside the oxygen, without colour. Lower right the open form, pale yellow. Arrows go from the red form to the other "
             "two, and from the colourless form to the open one.")
def four_forms_of_an_anthocyanin(c):
    page(c, FULL, 3.6)
    places = {"red": (3.0, 6.75), "blue": (10.4, 6.75), "pale": (3.0, 2.55), "open": (10.4, 2.55)}
    for form, (x, y) in places.items():
        pigment(c, form, x, y, 0.42)
    for (x, y), color, name in (((1.0, 8.75), RED, "red"), ((8.3, 8.75), VIOLET, "violet, then blue"), ((1.0, 0.45), "white", "no colour"), ((8.3, 0.45), "#F6EDB4", "pale yellow")):
        swatch(c, x, y, color, 0.7, 0.4)
        words(c, x + 0.55, y, name, pos="right")
    bent(c, (5.6, 6.9), (7.7, 6.9), 0.0, INK, 1.4)
    words(c, 6.65, 7.3, "H$^+$ leaves")
    bent(c, (2.6, 5.3), (2.6, 4.25), 0.0, INK, 1.4)
    words(c, 2.8, 4.8, "water sits down, H$^+$ leaves", pos="right")
    bent(c, (5.6, 2.55), (7.6, 2.55), 0.0, INK, 1.4)
    words(c, 6.6, 2.95, "ring opens")
