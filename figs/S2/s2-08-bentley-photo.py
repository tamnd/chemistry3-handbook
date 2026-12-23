"""S2, Chapter 8, fig:six-bentley-photo. The photograph at the start: a star of snow with six wide arms."""

from _s2 import Art, box, page

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("s2-08-bentley-photo", size=(FULL, 3.4), kind="photograph",
        alt="An old black and white photograph of a snow crystal. Six wide arms go out from its middle, and each arm ends in a plate with "
            "corners.")
def bentley_photo(c):
    page(c, FULL, 3.4)
    Art(c).shape(box(0.05, 0.75, 13.41, 8.58, 0.3), "#000000", None)
    photo.show(c, photo.read("photos/snow-star-872"), 9.0, (2.23, 8.45), credit=False)
    c.text((0.05, 0.32), "Photograph: Wilson Bentley, printed in 1902, public domain, cut to the crystal", pos="right", gap=0, size="small")
