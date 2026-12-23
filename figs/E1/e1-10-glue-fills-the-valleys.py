"""E1, Chapter 10, fig:glu-glue-fills-the-valleys. The same two surfaces with glue between them."""

from _e1_10 import GLUE, GLUE_EDGE, area, country, ground, page, words

from chb.figlib import FULL, figure


@figure("e1-10-glue-fills-the-valleys", size=(FULL, 2.0), kind="drawing",
        alt="The same two grey blocks with hills and valleys, a little farther apart. All the room between them is filled with yellow glue, so each place of both sides touches glue.")
def filled(c):
    page(c, FULL, 2.0)
    x0, x1, y = 0.2, 13.3, 2.6
    low, up = country(x0, x1, y)
    low = [(a, b - 0.1) for a, b in low]
    up = [(a, b + 0.1) for a, b in up]
    area(c, low + up[::-1], GLUE, GLUE_EDGE)
    ground(c, low, 0.95)
    ground(c, up, 4.25)
    words(c, 0.45, 3.85, "the upper surface", pos="right", gap=0)
    words(c, 0.45, 1.3, "the lower surface", pos="right", gap=0)
    words(c, 4.5, 2.62, "glue")
    words(c, 8.9, 2.55, "glue")
    words(c, x0 + (x1 - x0) / 2, 0.45, "Now every place has a neighbour.")
