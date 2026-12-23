"""A2, Chapter 14, fig:cld-field. The fourteen questions with the last one lit, and what this chapter adds."""

from _a2 import CARBON, GREY, WRONG, page, strip
from _a2_ideas import box, link

from chb.figlib import FULL, figure

H = 2.2


@figure("a2-14-field-verdict", size=(FULL, H), aspect="auto", kind="story",
        alt="Fourteen fields with the questions of the chapters. The fourteenth, write the verdict, is lit. Below it a pile of lines, an arrow to a card "
            "with seven steps, and an arrow to a card with the word verdict.")
def field_verdict(c):
    page(c, FULL, H)
    strip(c, 0, 13.46, 5.54, 14)
    a = box(c, 2.2, 1.35, 3.6, 1.5, ["many true", "sentences"], GREY)
    b = box(c, 6.9, 1.35, 3.6, 1.5, ["an order", "of seven steps"], CARBON, strong=True)
    v = box(c, 11.55, 1.35, 3.2, 1.5, ["one verdict"], WRONG, strong=True)
    link(c, a, b, width=1.3)
    link(c, b, v, width=1.3)
