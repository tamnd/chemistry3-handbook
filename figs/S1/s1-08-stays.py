"""S1, Chapter 8, fig:bnd-stays. A sheet of paper stays a ball."""

from _s1 import Art, page, strip
from _s1_08 import squash

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-08-stays", size=(FULL, 1.6), kind="story",
        alt="Three pictures. One: a sheet of paper. Two: two hands squash it into a small ball. Three: the hands have let go; the ball is a little larger, and it is still a ball.")
def stays(c):
    page(c, FULL, 1.6)
    for k, (x0, _, x1, _) in enumerate(strip(c, 3, FULL, 1.6, top=1.25)):
        squash(Art(c, ((x0 + x1) / 2, 0.75), 1.5), 2, k)
