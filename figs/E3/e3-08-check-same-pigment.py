"""E3, Chapter 8. Check question: four glasses with one pigment."""

from _e3_08 import BLUE, FULL, RED, SEA, VIOLET, cup, figure, page, words


@figure("e3-08-check-same-pigment", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four glasses with coloured water. A is violet, B is green, C is red and D is blue.")
def check_same_pigment(c):
    page(c, FULL, 1.75)
    for x, color, name in ((2.6, VIOLET, "A"), (5.35, SEA, "B"), (8.1, RED, "C"), (10.85, BLUE, "D")):
        cup(c, x, 1.1, 1.7, 2.9, color, 0.72)
        words(c, x, 0.55, name)
