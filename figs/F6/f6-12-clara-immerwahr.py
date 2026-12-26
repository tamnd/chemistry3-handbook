"""F6, Chapter 12, fig:brd-immerwahr. The portrait of Clara Immerwahr, about 1890."""

from _f6_12 import figure, page, photo

COLOURS = "real"


@figure("f6-12-clara-immerwahr", size=(2.2, 3.02), aspect="auto", kind="photograph",
        alt="An old portrait of a young woman, seen from her left side a little. She has fair hair, tied up, and a dark dress with a high collar. She holds a sheet of paper and looks past the camera.")
def clara(c):
    page(c, 2.2, 3.02)
    photo.show(c, photo.read("photos/clara-immerwahr"), 5.55, (0.01, 7.66), credit=False)
