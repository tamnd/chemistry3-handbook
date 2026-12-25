"""F6, Chapter 6, fig:atw-circles. The signs of 1808: the upper part of plate 4 of the New System of Chemical Philosophy."""

from _f6_06 import figure, page, photo


COLOURS = "real"


@figure("f6-06-dalton-circles", size=(3.18, 2.93), aspect="auto", kind="photograph",
        alt="An old printed page, plate 4, with the word Elements. Twenty small circles stand under Simple, each with a sign of "
            "its own: a dot, a line, a dark net, nothing, letters. Under Binary stand five pairs, and under Ternary four rows of "
            "three. All circles have numbers.")
def dalton_circles(c):
    page(c, 3.18, 2.93)
    photo.show(c, photo.read("photos/dalton-plate-4"), 2.54 * 3.18 - 0.02, (0.01, 7.43), credit=False)
