"""F6, Chapter 10, fig:dye-chintz. A piece of chintz from India, 18th century, a photograph with its source."""

from _f6_10 import GREY, figure, say

from chb.figlib import photo

CHINTZ = photo.read("photos/chintz-india-18th-century")
WIDTH = 0.55 * 5.3


@figure("f6-10-cloth-older-than-chemistry", size=(WIDTH, 2.95), aspect="auto", kind="photograph",
        alt="A piece of cream cotton with two broad pink stripes, a waving red band on each side, and between them red roses, blue leaves and small branches.")
def chintz(c):
    photo.show(c, CHINTZ, width=7.3, bar=False, credit=False)
    say(c, 0, -6.75, ["Photograph: Cooper Hewitt, Smithsonian", "Design Museum, public domain"], pos="right", color=GREY)
