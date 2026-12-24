"""F6, Chapter 9, fig:crd-field. The strip of the volume with the word of this chapter in colour."""

from _f6_09 import FULL, W, figure, page, strip


@figure("f6-09-field-order", size=(FULL, 0.98), aspect="auto", kind="map",
        alt="Fourteen fields in two rows, each with a date and one word. The ninth field, 1869, order, is in colour. The eight fields before it are black and the five after it are grey.")
def order(c):
    page(c, FULL, 0.98)
    strip(c, 0.05, W - 0.05, 2.38, 9)
