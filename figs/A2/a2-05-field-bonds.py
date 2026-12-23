"""A2, Chapter 5, fig:ifr-field. The strip of the fourteen questions with the field of this chapter."""

from _a2 import page, strip

from chb.figlib import FULL, figure

H = 0.88


@figure("a2-05-field-bonds", size=(FULL, H), kind="drawing",
        alt="Fourteen fields in two rows, one for each chapter. The fifth one, which bonds, is lit in purple.")
def field(c):
    page(c, FULL, H)
    strip(c, 0, 13.46, 2.15, 5)
