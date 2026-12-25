"""A3, Chapter 1, fig:ins-more-digits. Ten digits with the first one wrong, and two digits that are right. A model."""

from _a3 import RIGHT, STRUT, WRONG, cross, hook, model, page
from _a3_01 import cell, screen
from chb.figlib import FULL, figure


@figure("a3-01-misconception-more-digits", size=(FULL, 1.6), kind="drawing",
        alt="In the middle a cup with the words: made with 2.1 milligrams in a litre. On the left a screen with 7.139205864 and a cross. On the right a screen with "
            "2.1 and a tick.")
def digits(c):
    page(c, FULL, 1.6)
    cell(c, 6.13, 1.25, 1.2, 2.2, fill="#8CBCEB")
    c.text((6.73, 0.75), STRUT + "made with 2.1 mg/L")
    screen(c, 2.6, 2.6, "7.139205864", w=3.6, h=0.95)
    screen(c, 10.86, 2.6, "2.1", w=3.6, h=0.95)
    cross(c, 2.6, 1.45, 0.22, colour=WRONG, width=2.0)
    hook(c, 10.86, 1.5, 0.27, colour=RIGHT, width=2.2)
    c.arrow((5.8, 2.6), (4.6, 2.6), color="ink", width=1.0)
    c.arrow((7.66, 2.6), (8.86, 2.6), color="ink", width=1.0)
    model(c, 13.3, 3.8)
