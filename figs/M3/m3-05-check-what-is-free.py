"""M3, Chapter 5, fig:idx-check-free. Four parts with the lines that are still empty."""

from _propmap import FULL, figure, page, table


@figure("m3-05-check-what-is-free", size=(FULL, 1.9), kind="drawing",
        alt="A table with four parts. A wire that holds a lamp: length and load fixed. A shelf: length, depth and load fixed. The leg of a chair: length and load fixed, the section stays round. A pane in a frame: length and width fixed. "
            "The columns free size and root of the modulus hold question marks.")
def free(c):
    page(c, FULL, 1.9)
    table(c, 0.25, 4.6, (4.2, 4.9, 2.0, 1.85),
          (("part", "fixed", "free size", "slope"), ("a wire that holds a lamp", "length, load", "?", "?"), ("a shelf", "length, depth, load", "?", "?"),
           ("a round leg of a stool", "length, load", "?", "?"), ("a pane in its frame", "length, width, wind", "?", "?")), line=0.84, lefts=(0, 1))  # fmt: skip
