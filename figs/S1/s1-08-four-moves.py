"""S1, Chapter 8, fig:bnd-four-moves. Four cards with the words and with arrows for the hands."""

from _s1 import Art, card, page
from _s1_08 import towel_move

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-08-four-moves", size=(FULL, 3.0), kind="drawing",
        alt="Four cards with two hands, a towel and arrows. Squash: the arrows point to each other. Bend: both ends go up. Twist: the left arrow comes down in front of the towel, and the right arrow goes up in front of it. Stretch: the "
            "arrows point away from each other.")
def four_moves(c):
    page(c, FULL, 3.0)
    for k, move in enumerate(("squash", "bend", "twist", "stretch")):
        x, y = 0.05 + 6.76 * (k % 2), 3.86 * (1 - k // 2)
        card(c, x, y + 0.05, x + 6.6, y + 3.7, fill="#FFF6E3")
        Art(c).word((x + 3.3, y + 3.28), move)
        towel_move(Art(c, (x + 3.3, y + (1.95 if move != "bend" else 1.6)), 1.12), move, arrows=True)
