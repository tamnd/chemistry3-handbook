"""M1, Chapter 9, fig:cop-three-chains-by-chance. Three pairs with the same composition of the chain, half and half, and three different orders."""

from _m1_09 import GREY, ONE, THREE, draw_chain, key, page, string, words
from chb.figlib import FULL, figure


@figure("m1-09-three-chains-by-chance", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Three chains of sixty units, each in two rows, from equal amounts. With both ratios 0.02 full and open beads change places almost at each step. With both ratios 1 there is no order. With both ratios 10 there are long pieces of one kind.")
def three_chains_by_chance(c):
    page(c, FULL, 2.7)
    for k, (r, seed, name, colour) in enumerate(((0.02, 5, "one after the other", THREE), (1, 5, "without order", GREY), (10, 27, "long pieces", ONE))):
        y = 5.85 - 2.0 * k
        text = draw_chain(60, 0.5, r, r, seed)
        spots = [(4.1 + 0.3 * j, y) for j in range(30)] + [(4.1 + 0.3 * (29 - j), y - 0.55) for j in range(30)]
        string(c, spots, text, r=0.1, width=0.9)
        words(c, 0.3, y, f"$r_1 = r_2 = {r}$", pos="right")
        words(c, 0.3, y - 0.52, name, pos="right", colour=colour)
    key(c, 4.1, 0.45)
