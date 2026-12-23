"""E1, Chapter 9, fig:scl-skin. A strong base does to the fat of skin what it does to the fat in a pipe."""

from _e1 import FAT, page
from _e1_09 import BAD
from _e1_ideas import box, link

from chb.figlib import FULL, figure


@figure("e1-09-skin-becomes-soap", size=(FULL, 1.75), kind="map",
        alt="Two rows with the same step. Fat in the pipe with a strong base becomes soap, and the water takes it away. Fat in the skin with a "
            "strong base becomes soap, and the skin has a wound.")
def skin(c):
    page(c, FULL, 1.75)
    for y, where, end, colour in ((3.4, "fat in the pipe", ("the water", "takes it away"), "#0F6868"), (1.0, "fat in your skin", ("a wound that", "goes deeper"), BAD)):
        a = box(c, 1.6, y, 2.9, 0.95, where, FAT)
        b = box(c, 7.1, y, 2.0, 0.95, "soap")
        d = box(c, 11.7, y, 3.2, 1.2, end, colour, strong=True)
        link(c, a, b, "strong base")
        link(c, b, d)
    c.text((7.1, 2.2), "the same change, because it is the same kind of substance", color="mutedtext")
