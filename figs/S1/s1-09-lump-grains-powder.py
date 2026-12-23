"""S1, Chapter 9, fig:grn-lump-grains-powder. Sugar in three sizes."""

from _s1 import CM, Art, card, page
from _s1_09 import block, heap

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-09-lump-grains-powder", size=(FULL, 2.1), kind="drawing",
        alt="Three cards in a row. On the first card one big lump of sugar. On the second card a heap of sugar grains, and one can see each grain. On the "
            "third card a heap of sugar powder, white and smooth, in which no grain is to be seen.")
def lump_grains_powder(c):
    page(c, FULL, 2.1)
    for k, what in enumerate(("lump", "grains", "powder")):
        x0 = 0.05 + 4.53 * k
        card(c, x0, 0.05, x0 + 4.3, CM * 2.1 - 0.05, what)
        x = x0 + 2.15
        Art(c).shape([(x - 1.8, 1.35), (x + 1.8, 1.35), (x + 1.55, 2.3), (x - 1.55, 2.3)], "#4A4F5C", "#2B2B33", 1.0)
        if k == 0:
            block(Art(c), (x, 2.75), (1.75, 1.75, 1.6), 38, fill="#FFF3DC", line="#A5835A")
        else:
            heap(Art(c, (x, 1.75)), ("sugar", "powder")[k - 1], 1.35, seed=5)
