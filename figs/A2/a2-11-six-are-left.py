"""A2, Chapter 11, fig:noe-six-left. The wall of the ten suspects after the first clue."""

from _a2_11 import FULL, figure, page, wall, words


@figure("a2-11-six-are-left", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="The same ten cards. Numbers 1, 2 and 3 are grey and struck out, with the reason three large steps, and number 4 is grey and "
            "struck out, with the reason no large step. The cards 5 to 10 with the pattern 1, 2, 4 are still open.")
def left(c):
    page(c, FULL, 3.6)
    wall(c, out=(1, 2, 3, 4), feet={**dict.fromkeys((1, 2, 3), "3 large steps"), 4: "no large step"})
    words(c, 5.0, 8.88, "pattern 1, 2, 3")
    words(c, 11.86, 8.88, "1, 3, 5")
    words(c, 11.75, 3.65, "In the spectrum:")
    words(c, 11.75, 3.2, "2 large steps.")
    words(c, 11.75, 2.55, "Pattern 1, 2, 4,")
    words(c, 11.75, 2.1, "and six suspects")
    words(c, 11.75, 1.65, "are still on the list")
