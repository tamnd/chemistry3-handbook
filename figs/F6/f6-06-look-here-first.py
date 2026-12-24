"""F6, Chapter 6, fig:atw-look-first. The first four lines of the table of 1803, typed again on an old page."""

from _f6_06 import GREY, SIMPLE, WOOD, TABLE, figure, leaf, page, say, tidy


LINES = (("Hydrogen", SIMPLE["H"]), ("Azote", SIMPLE["N"]), ("Carbone", SIMPLE["C"]), ("Ammonia", TABLE[0][1]))
assert round(LINES[0][1] + LINES[1][1], 1) == LINES[3][1]


@figure("f6-06-look-here-first", size=(4.77, 2.1), aspect="auto", kind="drawing",
        alt="An old page with typed lines. Table of the relative weights of the ultimate particles of gaseous and other bodies. "
            "Hydrogen 1, Azote 4.2, Carbone 4.3, Ammonia 5.2. At the foot: John Dalton, read in 1803, printed in 1805.")
def look_here_first(c):
    page(c, 4.77, 2.1)
    lines = [r"\textit{Table of the relative weights of the ultimate}", r"\textit{particles of gaseous and other bodies.}", None, *(name for name, _ in LINES)]
    at = leaf(c, 1.0, 0.1, 11.1, 5.2, lines, source="John Dalton, read in 1803, printed in 1805", lead=0.55, indent=1.2)
    for k, (name, weight) in enumerate(LINES, 4):
        c.segment((4.6, at[k] - 0.1), (8.0, at[k] - 0.1), color=GREY, width=0.7, dash="dotted")
        say(c, 8.95, at[k], tidy(weight), pos="left", size="normalsize")
    c.segment((2.2, at[3]), (9.6, at[3]), color=WOOD, width=0.5)
