"""S15, Chapter 12, fig:sig-small-difference-of-large. The captain and the half width of a scale for ships."""

from _s15 import GREY, STRUT, page
from _s15_12 import SAID, SEEN, band

from chb.figlib import FULL, figure, tint

assert 20000 / 1000 == 20 and round(20 / 0.08) == 250


@figure("s15-12-small-difference-of-large", size=(FULL, 1.75), kind="drawing",
        alt=("A large ship with a captain on it, 20,000 t. Under it a long bar for the half width of the scale, 20 t, and a tiny bar for the "
             "captain, 0.08 t. The long bar is 250 times the tiny one."))
def draw(c):
    page(c, FULL, 1.75)
    c.path([(1.9, 3.3), (2.5, 2.3), (10.6, 2.3), (11.6, 3.3)], closed=True, width=1.2, fill=tint(GREY, 0.7))
    c.path([(3.1, 3.3), (3.1, 4.1), (5.0, 4.1), (5.0, 3.3)], width=1.0, fill=tint(GREY, 0.88))
    c.path([(3.6, 4.1), (3.6, 4.4), (4.1, 4.4), (4.1, 4.1)], width=0.8, fill=tint(SAID, 0.5))
    c.circle((9.6, 3.77), 0.08, width=0.8, fill="ink")
    c.segment((9.6, 3.69), (9.6, 3.48), width=1.2)
    c.path([(9.5, 3.3), (9.6, 3.48), (9.7, 3.3)], width=1.0)
    c.text((9.8, 3.8), STRUT + "captain, 80 kg", pos="right")
    c.text((6.5, 2.8), STRUT + "ship, 20,000 t")
    FULL_BAR = 9.0
    band(c, 0.4, 0.4 + FULL_BAR, 1.45, SEEN, 0.42)
    c.text((0.4 + FULL_BAR + 0.1, 1.45), STRUT + "half width, 20 t", pos="right")
    band(c, 0.4, 0.4 + FULL_BAR * 0.08 / 20, 0.6, SAID, 0.42)
    c.text((0.6, 0.6), STRUT + "the captain, 0.08 t", pos="right")
