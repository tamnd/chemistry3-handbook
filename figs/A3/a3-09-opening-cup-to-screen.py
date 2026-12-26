"""A3, Chapter 9, fig:clm-opening. A cup, a tube, and a hill on a screen."""

from _a3_09 import FIRST, STEEL, cup, page, screen, spot, tint, tube, words
from chb.figlib import FULL, figure

H = 2.6


@figure("a3-09-opening-cup-to-screen", size=(FULL, H), kind="drawing",
        alt="A cup of tea with one drop leaving it, an arrow to a steel tube of the length of a hand, and an arrow to a screen. On the screen is a "
            "flat line with one hill at 3.4 minutes.")
def draw(c):
    page(c, FULL, H)
    cup(c, 1.6, 2.35)
    c.circle((3.25, 3.0), 0.13, fill=tint("#92400E", 0.3), color="#92400E", width=0.8)
    words(c, 1.6, 1.55, "a cup of tea")
    words(c, 3.25, 3.6, "a drop", "mutedtext")
    c.arrow((3.55, 3.0), (4.35, 3.0), color="ink", width=1.3)
    tube(c, 4.75, 7.75, 3.0, 0.62, fill=tint(STEEL, 0.75), width=1.4)
    words(c, 6.25, 4.2, "a tube of steel,")
    words(c, 6.25, 3.75, "as long as a hand")
    words(c, 6.25, 2.1, "What happens in here?", "mutedtext")
    c.arrow((8.15, 3.0), (8.9, 3.0), color="ink", width=1.3)
    f = screen(c, 9.2, 1.7, 13.2, 5.6, [(3.4, 0.13, 1.0, 0.05, FIRST)], (0, 10), top=1.25)
    words(c, 11.2, 0.85, "a screen, ten minutes later")
    x, y = spot(f, 3.75, 0.95)
    words(c, x + 0.1, y, "3.4 minutes", FIRST, "right")
