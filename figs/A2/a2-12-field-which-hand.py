"""A2, Chapter 12, fig:hnd-field. The question of the chapter among the fourteen."""

from _a2_12 import FULL, WIDE, figure, page, strip


@figure("a2-12-field-which-hand", size=(FULL, 0.85), aspect="auto", kind="drawing",
        alt="Two rows of seven fields with the questions of the fourteen chapters. The field of Chapter 12, which hand, is in colour.")
def field(c):
    page(c, FULL, 0.85)
    strip(c, 0, WIDE, 2.11, 12)
