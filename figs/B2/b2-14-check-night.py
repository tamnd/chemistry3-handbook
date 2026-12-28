"""B2, Chapter 14, check night."""

from _b2_14 import GREY, page, panel, words

from chb.figlib import FULL, figure

H = 2.2


@figure("b2-14-check-night", size=(FULL, H), kind="drawing",
        alt="Four numbered lines. 1: fatty acids go from fat tissue to the liver. 2: lactate goes from the red blood cells to the liver. 3: glucose goes from the muscle to the blood. 4: glucose goes from the liver to the brain.")
def f(c):
    page(c, FULL, H)
    for k, (a, t, b) in enumerate((("fat tissue", "fatty acids", "liver"), ("red blood cells", "lactate", "liver"), ("muscle", "glucose", "blood"), ("liver", "glucose", "brain"))):
        y = 4.9 - 1.25 * k
        panel(c, 1.2, y - 0.5, 12.3, y + 0.5, GREY)
        words(c, 1.75, y, str(k + 1), "#1D4ED8")
        words(c, 3.9, y, a)
        c.arrow((5.6, y - 0.15), (9.1, y - 0.15), color="ink", width=1.8)
        words(c, 7.3, y + 0.2, t)
        words(c, 10.6, y, b)
