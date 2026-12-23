"""S1, Chapter 5, fig:clr-window-of-wood. Teddy in his house, a wall with a board of wood in the window, and the cat outside."""

from _s1 import page
from _s1_05 import house

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-05-window-of-wood", size=(FULL, 2.2), kind="drawing",
        alt="A house from the side. Teddy sits in a dim room and looks at the wall. The window in the wall is closed with a board of wood. The cat sits outside in the Sun.")
def window_of_wood(c):
    page(c, FULL, 2.2)
    house(c, 1.2, 12.26, 5.54, "wood", bear="sad")
