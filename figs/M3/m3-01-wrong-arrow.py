"""M3, Chapter 1, Section 3. The short cut from the name to the number."""

# names
from _m3 import GREY, RIGHT, WRONG, arrow, cross, page, says, words

from chb.figlib import FULL, MAIN, figure, tint
# end

H = 2.1


@figure("m3-01-wrong-arrow", size=(FULL, H), kind="map",
        alt="Four cards. A red crossed arrow leads from the name steel 4130 straight to the strength. Green arrows lead from the name down to process, on to structure and up to the strength.")
def draw(c):
    page(c, FULL, H)
    for x, y, lines, colour in ((2.4, 4.1, [r"\textbf{the name}", "steel 4130"], GREY), (11.1, 4.1, [r"\textbf{property}", "strength in MPa"], GREY),
                                (4.6, 1.5, [r"\textbf{process}", "what was done to it?"], RIGHT), (8.9, 1.5, [r"\textbf{structure}", "what is inside?"], RIGHT)):
        c.rounded_rect(x - 1.75, y - 0.55, x + 1.75, y + 0.55, 0.14, color=colour, width=1.0, fill=tint(colour, 0.92), layer=MAIN)
        words(c, x, y, lines)
    arrow(c, 4.25, 4.1, 9.25, 4.1, colour=WRONG)
    cross(c, 6.75, 4.1, r=0.3, width=2.4)
    words(c, 6.75, 4.75, "the short cut", colour=WRONG)
    arrow(c, 2.4, 3.45, 3.5, 2.15, colour=RIGHT)
    arrow(c, 6.4, 1.5, 7.1, 1.5, colour=RIGHT)
    arrow(c, 10.0, 2.15, 11.1, 3.45, colour=RIGHT)
    says(c, 13.35, 0.25, "drawn")
