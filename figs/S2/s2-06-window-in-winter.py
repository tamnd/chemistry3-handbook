"""S2, Chapter 6, fig:dew-window-in-winter. Drops on the inside of a window in winter."""

from _s2 import CM, Art, floor, ground, page, person
from _s2_06 import winter_window

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-window-in-winter", size=(FULL, 2.9), kind="drawing",
        alt=("A warm room with a large window. Behind the window lies snow on a hill and on a fir tree. The panes are full of clear drops "
             "on the side of the room. Mai stands on the floor beside the window and looks at the drops."))
def window_in_winter(c):
    page(c, FULL, 2.9)
    b = (0.05, 0.05, CM * FULL - 0.05, CM * 2.9 - 0.05)

    ground(c, *b, wall="#FDEFD3")
    floor(c, b, 1.3)
    winter_window(Art(c, (5.6, 2.15)), 6.6, 4.5)
    person(c, "mai", (3.0, 0.7), 0.8, look=(1, 0.3))
