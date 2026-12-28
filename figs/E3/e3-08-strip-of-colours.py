"""E3, Chapter 8. Red cabbage water against the pH, after a review."""

from _e3_08 import CABBAGE, FULL, field, figure, page, words


@figure("e3-08-strip-of-colours", size=(FULL, 1.7), aspect="auto", kind="drawing",
        alt="A strip of twelve fields for pH 1 to 12. Red at 1 and 2, pink at 3, violet from 4 to 6, blue at 7 and 8, green "
             "from 9 to 11, yellow at 12.")
def strip_of_colours(c):
    page(c, FULL, 1.7)
    for k in range(1, 13):
        x = 1.13 + 1.02 * (k - 1)
        field(c, x - 0.51, 1.5, x + 0.51, 3.0, fill=CABBAGE[k], color="white", width=1.0)
        words(c, x, 3.4, str(k))
    words(c, 0.62, 3.95, "pH", pos="right", color="mutedtext")
    for a, b, name in ((1, 2, "red"), (3, 3, "pink"), (4, 6, "violet"), (7, 8, "blue"), (9, 11, "green"), (12, 12, "yellow")):
        x0, x1 = 1.13 + 1.02 * (a - 1) - 0.42, 1.13 + 1.02 * (b - 1) + 0.42
        c.segment((x0, 1.25), (x1, 1.25), color=CABBAGE[a], width=2.0)
        words(c, (x0 + x1) / 2, 0.8, name)
