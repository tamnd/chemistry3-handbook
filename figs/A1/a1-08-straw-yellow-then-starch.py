"""A1, Chapter 8, fig:rdx-straw. The flask at five moments of a titration with thiosulfate. The colours are about real."""

from _a1_08 import BLUE, IODINE, STRAW, STRUT, W, flask, lines, page

from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.0
MOMENTS = ((IODINE, ("brown",)), (STRAW, ("straw yellow",)), (BLUE, ("starch goes in",)), ("#5E6A9E", ("one drop", "before the end")), ("#EDF4F7", ("clear:", "the end")))


@figure("a1-08-straw-yellow-then-starch", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five conical flasks in a row: the first is brown, the second straw yellow, the third dark blue after the starch, the fourth still blue one drop before "
            "the end, and the fifth is clear.")
def straw(c):
    page(c, FULL, H)
    for k, (colour, words) in enumerate(MOMENTS):
        x = W / 10 * (2 * k + 1)
        flask(c, x, 1.5, 1.78, 0.55, colour)
        lines(c, x, 0.65, words)
        c.text((x, 4.65), STRUT + str(k + 1), color="mutedtext")
        if k < 4:
            c.arrow((x + 1.0, 3.2), (x + 1.7, 3.2), color="muted", width=0.9)
