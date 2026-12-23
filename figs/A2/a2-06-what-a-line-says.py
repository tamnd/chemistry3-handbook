"""A2, Chapter 6, fig:cnm-three-readings-table. Four readings of a carbon line, and which of them may strike out a suspect."""

from _a2 import CARBON, GREY, cross, hook, page, tint
from _a2_06 import words

from chb.figlib import FULL, figure

H = 2.35
ROWS = (("how many lines", "at least so many kinds of carbon atoms", True), ("the place on the ruler", "what sits on the atom, by zones", True),
        ("the two DEPT spectra", "how many hydrogen atoms sit on it", True), ("the height", "nothing certain, and no number of atoms", False))


@figure("a2-06-what-a-line-says", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with four readings. The number of lines says at least so many kinds of carbon. The place says what sits on the atom. DEPT says how many hydrogen atoms sit on it. "
            "These three may strike out a suspect. The height says nothing certain and may not.")
def says(c):
    page(c, FULL, H)
    for x, head in ((0.35, "You read"), (4.55, "It says"), (11.0, "May strike out")):
        words(c, x, 5.55, rf"\textbf{{{head}}}", pos="right", gap=0)
    for k, (read, tells, yes) in enumerate(ROWS):
        y = 4.55 - 1.17 * k
        colour = CARBON if yes else GREY
        c.rounded_rect(0.1, y - 0.5, 13.36, y + 0.5, 0.1, color=colour, width=1.0, fill=tint(colour, 0.9))
        words(c, 0.35, y, read, pos="right", gap=0)
        words(c, 4.55, y, tells, pos="right", gap=0)
        (hook if yes else cross)(c, 12.2, y)
