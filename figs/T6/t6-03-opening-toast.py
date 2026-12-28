"""T6, Chapter 3, fig:sel-opening-toast. One slice of bread before the toaster and after it. The picture is a photograph, and the words stand beside it."""

from _t6 import page, words
from _t6_03 import same

from chb.figlib import FULL, figure

COLOURS = "real"
from chb.figlib import photo


@figure("t6-03-opening-toast", size=(FULL, 3.3), kind="photograph",
        alt="A photograph of a slice of white bread in two halves. The left half is pale. The right half is toasted: its middle is "
            "brown, its edge is still pale, and near the top there is a dark place.")
def views(c):
    page(c, FULL, 3.3)
    photo.show(c, photo.read("photos/toast-before-and-after"), 8.2, (0.1, 8.2), credit=False)
    words(c, 8.75, 6.9, ["Left:", "the bread."], pos="right", gap=0)
    words(c, 8.75, 4.9, ["Right:", "the same slice,", "after the toaster."], pos="right", gap=0)
    words(c, 8.75, 2.4, ["Pale, brown and dark,", "after one time", "in one toaster."], pos="right", colour="mutedtext", gap=0)
