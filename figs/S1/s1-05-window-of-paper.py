"""S1, Chapter 5, fig:clr-window-of-paper. The window of paper, dry and after rain."""

from _s1 import number, page
from _s1_05 import house

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-05-window-of-paper", size=(FULL, 2.2), kind="drawing",
        alt="Two pictures of the house from the side. One: the Sun shines, the window is of paper and Teddy smiles. Two: it rains, the paper is torn, water drops fall into the room, and a puddle lies on the floor.")
def window_of_paper(c):
    page(c, FULL, 2.2)
    house(c, 0.05, 6.58, 5.54, "paper", pet=False)
    number(c, (0.6, 5.0), 1)
    house(c, 6.88, 13.41, 5.54, "torn", rain=True, bear="o")
    number(c, (7.43, 5.0), 2)
