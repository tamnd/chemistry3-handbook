"""S1, Chapter 5, fig:clr-more-sheets. One, two and four sheets of baking paper on the picture. Each hides a part of what is left."""

from _s1 import Art, box, number, page
from _s1_05 import picture, sheet

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-05-one-two-four-sheets", size=(FULL, 2.0), kind="drawing",
        alt="Three pictures of the same cat under baking paper. One sheet: the cat is pale. Two sheets: it is paler. Four sheets: only a pale shape of it is left.")
def one_two_four_sheets(c):
    page(c, FULL, 2.0)
    for k, n in enumerate((1, 2, 4)):                        # the number is the number of the sheets
        x = 2.19 + 4.54 * k
        Art(c).shape(box(x - 2.14, 0.05, x + 2.14, 5.03, 0.3), "#FFF6E3", "#C9B99C", 1.0)
        number(c, (x - 1.64, 4.53), n)
        picture(Art(c, (x + 0.05, 0.45), 0.98))
        for i in range(n):
            sheet(Art(c, (x + 0.2 + 0.12 * i, 0.3 + 0.1 * i), 0.98), "baking", 3.0, 3.35, veil=(0.5, 0.36, 0.33, 0.3)[i])
