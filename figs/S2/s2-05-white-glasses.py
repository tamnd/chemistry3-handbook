"""S2, Chapter 5, fig:stm-white-glasses. The opening: Grandfather comes in from the cold, and his glasses are white."""

import numpy as np
from _s2 import INK, Art, box, ground, page, person
from _s2_05 import SNOW, glasses, hat

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-05-white-glasses", size=(FULL, 3.3), kind="story",
        alt="Grandfather stands in the open door of a warm room, and he laughs. He has a hat, and both of his glasses are white, so nobody can see his eyes. "
            "Outside it snows. Mai and Sam stand in the room and laugh with him.")
def white_glasses(c):
    page(c, FULL, 3.3)
    ground(c, 0.05, 0.05, 13.41, 8.33, floor=1.9)
    a = Art(c)
    a.shape(box(1.0, 1.9, 5.0, 8.0, 0.06), "#FFFFFF", "#7A4B22", 1.6)
    a.shape(box(1.3, 1.9, 4.7, 7.7, 0.04), "#CFE3EF", "#7A4B22", 1.2)
    a.shape(box(1.3, 1.9, 4.7, 3.1, 0.04), SNOW, None)
    for x, y in ((1.7, 7.0), (2.2, 5.9), (1.6, 4.6), (4.3, 7.2), (4.45, 5.6), (2.7, 7.35), (3.6, 7.4), (1.75, 3.6), (4.4, 4.1)):
        a.dot((x, y), 0.075, "#FFFFFF", "#9DB6C6", 0.6)
    door = np.array([(4.7, 1.9), (6.0, 1.2), (6.0, 8.05), (4.7, 7.7)])
    a.made(door, "wood", 90)
    a.dot((5.7, 4.5), 0.13, "#F6C34C", INK, 1.0)
    g = person(c, "grandfather", (3.15, 1.0), 0.72, left=(-1.25, 2.1), right=(1.35, 2.4))
    glasses(g)
    hat(g, "#3F8F68")
    person(c, "mai", (8.0, 0.9), 0.72, left=(-1.75, 3.7), right=(1.1, 2.0), look=(-1.0, 0.4))
    person(c, "sam", (11.2, 0.9), 0.72, left=(-0.9, 2.2), right=(1.25, 2.2), look=(-1.0, 0.4))
