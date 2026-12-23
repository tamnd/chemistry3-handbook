"""A2, Chapter 1, fig:clu-field. The fourteen questions of the volume, with the first one lit."""

from _a2 import page, strip

from chb.figlib import FULL, figure

H = 0.9


@figure("a2-01-field-strike-out", size=(FULL, H), aspect="auto", kind="story",
        alt="Fourteen fields in two rows with the questions of the chapters: strike out, how heavy, count the chances, what left, which bonds, how many kinds, what is "
            "around it, who lives next door, who left, what is joined, which place, which hand, how sure, write the verdict. The first field is lit.")
def field(c):
    page(c, FULL, H)
    strip(c, 0.05, 13.41, 2.2, 1)
