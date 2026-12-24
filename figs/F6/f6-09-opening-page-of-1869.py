"""F6, Chapter 9, fig:crd-opening. The sheet of 1869 as it was printed, a facsimile that is in the public domain."""

from _f6_09 import figure, say

from chb.figlib import photo

SHEET = photo.read("photos/mendeleev-table-1869")


@figure("f6-09-opening-page-of-1869", size=(2.8, 3.6), aspect="auto", kind="photograph",
        alt="The printed sheet of 1869 with a Russian title. Six columns of elements with their weights, from hydrogen, 1, to lead, 207. Four lines have only a question mark "
            "and a weight: 45, 68, 70 and 180. Seven more question marks stand before a symbol or behind a weight. At the foot is the name D. Mendeleev.")
def opening(c):
    photo.show(c, SHEET, width=6.98, bar=False, credit=False)
    say(c, 6.98, -8.85, "facsimile, public domain", pos="left", color="mutedtext")
