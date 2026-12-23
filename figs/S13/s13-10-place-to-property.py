"""S13, Chapter 10, fig:tre-place-to-property. From the place in the table to the properties, and back."""

from _s13 import page
from _s13_10 import ALONG, DOWN
from _s13_tags import box, link

from chb.figlib import FULL, figure


@figure("s13-10-place-to-property", size=(FULL, 2.9), kind="map",
        alt="A map. The place in the table, row and group, leads to the shells and the outer electrons. These lead to the pull on the outer electron. The pull leads "
            "to three boxes: the size, the price of the first electron, metal or non-metal. The last one leads to the oxide, base or acid. A dashed "
            "arrow goes back from the oxide to the place.")
def place(c):
    page(c, FULL, 2.9)
    a = box(c, 2.2, 6.1, 3.7, 1.15, ["place:", "row and group"], colour=ALONG, strong=True)
    b = box(c, 6.75, 6.1, 3.5, 1.15, ["shells and", "outer electrons"])
    d = box(c, 11.3, 6.1, 3.7, 1.15, ["pull on the", "outer electron"], colour="#BE123C")
    e = box(c, 11.3, 3.6, 3.7, 0.8, "size")
    f = box(c, 6.75, 3.6, 3.5, 0.8, "first price")
    g = box(c, 6.75, 1.35, 3.5, 1.15, ["metal or", "non-metal"])
    h = box(c, 2.2, 1.35, 3.7, 1.15, ["oxide:", "base or acid"], colour=DOWN)
    link(c, a, b)
    link(c, b, d)
    link(c, d, e)
    link(c, d, f)
    link(c, f, g)
    link(c, g, h)
    link(c, h, a, "and back", side=-1, dash="dashed")
