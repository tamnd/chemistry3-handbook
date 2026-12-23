"""S1, Chapter 3, fig:fee-rough-and-smooth. Bark and a tile, side by side."""

from _s1 import Art, card, page
from _s1_03 import bark, finger, tile

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-03-rough-and-smooth", size=(FULL, 1.95), kind="drawing",
        alt="Two cards. On the left the finger of Mai goes over the bark of a tree, which is full of deep lines. On the right the finger goes over a white tile with a blue line, which shines.")
def rough_and_smooth(c):
    page(c, FULL, 1.95)
    for k, w in enumerate(("rough", "smooth")):
        x = 0.05 + 6.76 * k
        card(c, x, 0.05, x + 6.6, 4.9, w, fill="#FFF6E3")
        (bark if k == 0 else tile)(Art(c), x + 0.9, 1.05, x + 5.7, 4.6)
        finger(Art(c, (x + 3.0, 2.0), 0.8, turn=15))
