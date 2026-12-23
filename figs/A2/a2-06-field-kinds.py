"""A2, Chapter 6, fig:cnm-field. The strip of the fourteen questions, with the question of this chapter in the colour of the carbon."""

from _a2 import page, strip

from chb.figlib import FULL, figure

H = 0.9


@figure("a2-06-field-kinds", size=(FULL, H), aspect="auto", kind="story",
        alt="The fourteen questions of the volume in two rows of seven fields. The sixth field, how many kinds, is in colour.")
def field_kinds(c):
    page(c, FULL, H)
    strip(c, 0.05, 13.41, 2.2, 6)
