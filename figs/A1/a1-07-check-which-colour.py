"""A1, Chapter 7, fig:edt-check-colour. Four glasses for the check: blue, wine red, violet and yellow."""

from _a1_07 import BLUE, RED, STRUT, VIOLET, flask, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("a1-07-check-which-colour", size=(FULL, 1.7), aspect="auto", kind="drawing",
        alt="Four flasks with numbers. Glass 1 is blue, glass 2 is wine red, glass 3 is violet and glass 4 is yellow.")
def glasses(c):
    page(c, FULL, 1.7)
    for k, (colour, words) in enumerate(((BLUE, "blue"), (RED, "wine red"), (VIOLET, "violet"), ("#E8C52A", "yellow"))):
        x = 1.75 + 3.32 * k
        flask(c, x, 1.0, 2.5, colour)
        c.text((x, 3.9), STRUT + f"glass {k + 1}")
        c.text((x, 0.45), STRUT + words, color="mutedtext")
