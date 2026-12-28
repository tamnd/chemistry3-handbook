"""Q2, Chapter 13, fig:aga-find-holes. An invented paragraph about a crystal for the check."""
from _q2_13 import FULL, INK, figure, file, lines, page, tint

TEXT = ("The volume of the silver crystal was computed with a common", "functional for solids. The inner electrons were replaced by", "potentials from a standard library. The plane waves went up to",
        "a high energy, and the grid of points was dense. We computed", "the energy at some volumes near the lowest place and laid a", "curve through them. The result is 17.9 Å$^3$ for each atom.", "The calculations ran on our own computer.")


@figure("q2-13-check-find-nine-holes", size=(FULL, 2.1), kind="drawing", alt="A sheet with an invented paragraph: " + " ".join(TEXT).replace("$^3$", "3"))
def chart(c):
    page(c, FULL, 2.1)
    file(c, 0.9, 0.15, 12.5, 5.2, fill=tint(INK, 0.97))
    lines(c, 1.3, 4.65, *TEXT, pos="right", step=0.65)
