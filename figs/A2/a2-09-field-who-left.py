"""A2, Chapter 9, fig:exh-field. The strip of the fourteen questions with the ninth one in colour."""

from _a2_09 import FULL, STRUT, WIDE, figure, page, strip


@figure("a2-09-field-who-left", size=(FULL, 1.15), aspect="auto", kind="story",
        alt="Fourteen fields in two rows, one for each chapter, each with a short question. The ninth field is blue and asks: who left? The "
            "eight fields before it have black words, and the five after it have grey words.")
def field(c):
    page(c, FULL, 1.15)
    strip(c, 0, WIDE, 2.9, 9)
    c.text((WIDE / 2, 0.35), STRUT + "Case 9: a witness that says something by its silence")
