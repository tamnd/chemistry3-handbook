"""M3, Chapter 5, fig:idx-check-limit. Four jobs, and the question which limit rules."""

from _propmap import FULL, figure, page, table


@figure("m3-05-check-which-limit", size=(FULL, 1.9), kind="drawing",
        alt="A table with four parts and what happens when they are a little too weak or too soft. A shelf that sags so that books slide. A hook for a heavy lamp. The arm of a telescope. A rope for a boat. The column for the limit holds question marks.")
def limits(c):
    page(c, FULL, 1.9)
    table(c, 0.25, 4.6, (4.3, 5.9, 2.75), (("part", "what must not happen", "stiff or strong?"), ("a shelf", "it sags by a finger", "?"), ("a hook for a lamp", "it opens and the lamp falls", "?"),
          ("the tube of a telescope", "the star leaves the picture", "?"), ("a rope for a boat", "it tears in the wind", "?")), line=0.84, lefts=(0, 1))  # fmt: skip
