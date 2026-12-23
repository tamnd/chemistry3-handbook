"""S1, Chapter 8, fig:bnd-problem-which-move. Twist, stretch, squash, bend, without words."""

from _s1 import Art, box, number, page
from _s1_08 import GREEN, GREEN_LINE, towel_move

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-08-problem-which-move", size=(FULL, 2.4), kind="drawing",
        alt="Four pictures of two hands with a green towel and arrows. One: the left arrow goes down round the towel, the right arrow goes up round it, and the towel is like a rope. Two: the arrows point away from each other. Three: the arrows point to "
            "each other. Four: both ends of the towel go up.")
def which_move(c):
    page(c, FULL, 2.4)
    for k, move in enumerate(("twist", "stretch", "squash", "bend")):
        x, y = 0.05 + 6.76 * (k % 2), 3.08 * (1 - k // 2)
        Art(c).shape(box(x, y + 0.05, x + 6.6, y + 2.95, 0.3), "#FFF6E3", "#C9B99C", 1.0)
        towel_move(Art(c, (x + 3.4, y + (1.8 if move != "bend" else 1.45)), 1.0), move, (GREEN, GREEN_LINE), arrows=True, who="sam")
        number(c, (x + 0.5, y + 2.45), k + 1)
