"""S2, Chapter 3, fig:bck-icicle. Mai and Sam stand in the room and look through a window at an icicle on a roof."""

import numpy as np
from _s2 import CM, SKY, Art, box, drop, ground, page, person, spline, the_sun
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-icicle", size=(FULL, 3.2), kind="drawing",
        alt="Mai and Sam stand in a room, on the left and on the right of a closed window. Through the window they see the roof of the next house with snow on it, "
            "and the Sun. Three icicles hang from the edge of the roof. A drop runs down the longest one. Nobody stands under them.")
def icicle(c):
    page(c, FULL, 3.2)
    h = CM * 3.2 - 0.05
    ground(c, 0.05, 0.05, 13.41, h, floor=1.0)
    a = Art(c)
    a.shape(box(3.7, 2.2, 9.75, h - 0.35, 0.1), "#C98B4E", "#7A4B22", 1.4)
    a.shape(box(3.95, 2.45, 9.5, h - 0.6, 0.04), SKY, "#7A4B22", 1.0)
    the_sun(Art(c, (4.85, h - 1.45), 0.5))
    a.shape([(6.1, 6.0), (9.5, 6.0), (9.5, 2.45), (6.1, 2.45)], "#F0D9B4", "#9A6A3A", 1.0)
    a.shape(box(7.4, 2.95, 8.8, 4.1, 0.04), "#DDF2FB", "#7A4B22", 1.4)
    a.shape([(5.5, 5.75), (9.5, 5.75), (9.5, 7.35), (7.5, 7.35)], "#B5533C", "#6E2C1E", 1.2)
    a.shape(spline([(5.45, 5.85), (6.6, 6.75), (7.5, 7.45), (9.45, 7.45), (9.45, 6.5), (8.4, 6.35), (7.4, 6.2), (6.4, 5.9)]), "#FFFFFF", "#9FB7C6", 1.2)
    for x, d, w in ((5.75, 1.9, 0.17), (6.35, 0.95, 0.13), (6.85, 1.25, 0.14)):
        a.made(np.array([(x - w, 5.75), (x + w, 5.75), (x + 0.5 * w, 5.75 - 0.6 * d), (x, 5.75 - d), (x - 0.5 * w, 5.75 - 0.6 * d)]), "ice")
    drop(a, (5.75, 3.45), 0.1)
    for q in ((3.7, 2.2, 3.95, h - 0.35), (9.5, 2.2, 9.75, h - 0.35), (3.7, h - 0.6, 9.75, h - 0.35)):
        a.shape(box(*q, 0.03), "#C98B4E", "#7A4B22", 1.0)
    a.shape(box(3.45, 1.95, 10.0, 2.25, 0.06), "#C98B4E", "#7A4B22", 1.3)
    person(c, "mai", (2.0, 0.45), 0.78, right=(2.1, 3.6), look=(1, 0.6), mood="o")
    person(c, "sam", (11.4, 0.45), 0.78, left=(-2.1, 3.6), look=(-1, 0.6))
