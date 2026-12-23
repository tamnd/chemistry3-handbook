"""S1, Chapter 5, fig:clr-two-reasons. A window of glass: Teddy sees the cat, and the rain stays out."""

from _s1 import number, page
from _s1_05 import house

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-05-window-two-reasons", size=(FULL, 2.2), kind="drawing",
        alt="Two pictures of the house from the side, with a window of glass. One: the Sun shines, and Teddy looks through the glass at the cat. Two: it rains, and the room is dry.")
def window_two_reasons(c):
    page(c, FULL, 2.2)
    house(c, 0.05, 6.58, 5.54, "glass")
    number(c, (0.6, 5.0), 1)
    house(c, 6.88, 13.41, 5.54, "glass", rain=True)
    number(c, (7.43, 5.0), 2)
