"""F6, Chapter 11, fig:irb-look-first. Four atomic weights of one metal, on four pages of a notebook."""

from _f6_11 import CREAM, FULL, GREY, INK, SOURCE, WOOD, arrow, figure, page, rect, say

FOUND = (("140", "first"), ("145.8", "later"), ("173.8", "later"), ("225", "in July 1902"))


@figure("f6-11-look-here-first", size=(FULL, 1.75), aspect="auto", kind="story",
        alt="Four sheets of a notebook in a row. On each stands: atomic weight of the metal in the salt, and then a number: 140, 145.8, 173.8 and 225. Under the sheets stands: first, later, later, in July 1902.")
def look(c):
    page(c, FULL, 1.75)
    for k, (m, day) in enumerate(FOUND):
        x = 0.1 + 3.42 * k
        rect(c, x, 0.75, x + 2.95, 4.2, WOOD, CREAM, 1.0)
        for j in range(4):
            c.segment((x + 0.2, 1.15 + 0.25 * j), (x + 2.75, 1.15 + 0.25 * j), color="#E5D9B8", width=0.7)
        say(c, x + 1.47, 3.75, ["atomic weight of the", "metal in the salt"], color=GREY)
        say(c, x + 1.47, 2.55, rf"\textbf{{{m}}}", color=SOURCE, size="Large")
        say(c, x + 1.47, 0.36, day, color=INK)
        if k < 3:
            arrow(c, (x + 3.0, 2.5), (x + 3.4, 2.5))
