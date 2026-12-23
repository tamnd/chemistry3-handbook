"""A2, Chapter 13, fig:wrg-field. The fourteen questions with the thirteenth one lit, and the two parts of an answer."""

from _a2_13 import FULL, RIGHT, STRUT, WIDE, WRONG, box, figure, link, page, strip


@figure("a2-13-field-how-sure", size=(FULL, 2.2), aspect="auto", kind="story",
        alt="Fourteen fields with the questions of the chapters. The thirteenth, how sure, is lit. Below it a card with the words "
            "the structure, a plus sign, a card with the words the doubt that is left, and an arrow to a card with the word verdict.")
def field_how_sure(c):
    page(c, FULL, 2.2)
    strip(c, 0, WIDE, 5.54, 13)
    box(c, 2.2, 1.35, 3.6, 1.5, ["the structure"], RIGHT)
    b = box(c, 6.7, 1.35, 3.6, 1.5, ["the doubt", "that is left"], WRONG)
    v = box(c, 11.55, 1.35, 3.2, 1.5, ["the verdict"], WRONG, strong=True)
    c.text((4.45, 1.35), STRUT + r"\Large $+$")
    link(c, b, v, width=1.3)
