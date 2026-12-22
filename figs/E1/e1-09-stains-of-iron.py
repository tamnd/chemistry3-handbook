"""E1, Chapter 9, fig:scl-tub. A brown stain where a tap has dripped for a long time."""

from _e1 import page
from _e1_09 import name_in_photo

from chb.figlib import WIDE, figure, photo


@figure("e1-09-stains-of-iron", size=(WIDE, 3.0), kind="photograph",
        alt="A white bathtub at a tiled wall. Below the tap a wide brown stripe runs from the rim down the wall of the tub, darkest in its "
            "middle and near the floor.")
def tub(c):
    page(c, WIDE, 3.0)
    a = photo.show(c, photo.read("photos/bathtub-rust-stain"), 10.3, (0, 7.45))
    name_in_photo(c, a, (500, 380), "iron and oxygen", to=(2.2, -0.6))
    name_in_photo(c, a, (95, 330), "clean enamel", to=(0.9, -1.0))
