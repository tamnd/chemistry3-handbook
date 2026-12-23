"""S1, Chapter 3, fig:fee-sock-near. The loops of a sock under a hand lens: first let go, then pulled."""

from _s1 import Art, card, lens, page
from _s1_03 import loops

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-03-sock-near", size=(FULL, 2.2), kind="drawing",
        alt="Two hand lenses. In the left one the loops of a sock are round and close together. In the right one the sock is pulled, and the same loops are long and thin.")
def sock_near(c):
    page(c, FULL, 2.2)
    for k, w in enumerate(("not pulled", "pulled")):
        x = 0.05 + 6.76 * k
        card(c, x, 0.05, x + 6.6, 5.54, w, fill="#FFF6E3")
        p, r = (x + 2.9, 3.2), 1.95
        loops(Art(c, p), r, *((0.95, 1.25) if k == 0 else (0.72, 1.85)))
        lens(c, p, r, handle=-38)
