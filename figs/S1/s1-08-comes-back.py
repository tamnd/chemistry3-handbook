"""S1, Chapter 8, fig:bnd-comes-back. A sponge comes back."""

from _s1 import Art, page, strip
from _s1_08 import squash

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-08-comes-back", size=(FULL, 1.6), kind="story",
        alt="Three pictures. One: a yellow sponge lies on a table. Two: two hands squash it, and it is narrow. Three: the hands have let go, and the sponge is as wide as before.")
def comes_back(c):
    page(c, FULL, 1.6)
    for k, (x0, _, x1, _) in enumerate(strip(c, 3, FULL, 1.6, top=1.25)):
        squash(Art(c, ((x0 + x1) / 2, 0.75), 1.35), 0, k)
