"""E1, Chapter 9, fig:scl-ring. Rings of dried drops on a tap."""

from _e1 import page
from _e1_09 import name_in_photo

from chb.figlib import WIDE, figure, photo


@figure("e1-09-ring-of-a-drop", size=(WIDE, 3.2), kind="photograph",
        alt="A tap of polished metal. Its upright pipe and its round body have many small pale rings, each as large as a drop. On the flat "
            "ring in the middle and on the lever the pale spots have grown together to a rough crust.")
def tap(c):
    page(c, WIDE, 3.2)
    a = photo.show(c, photo.read("photos/tap-with-limescale"), 8.3, (0, 7.9))
    name_in_photo(c, a, (545, 575), "one drop, one ring", to=(1.1, 0.95))
    name_in_photo(c, a, (640, 330), "many drops: a crust", to=(1.2, 1.5))
