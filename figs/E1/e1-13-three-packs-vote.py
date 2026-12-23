"""E1, Chapter 13, fig:cla-three-packs. Three invented packs with three claims, and five empty stars under each."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, PLUM, front, star

from chb.figlib import FULL, figure


@figure("e1-13-three-packs-vote", size=(FULL, 2.55), kind="drawing",
        alt="Three packs side by side, each with the word example. A tube says chemical-free, a bottle says 100 percent natural, a box says "
            "clinically tested. Under each pack are five empty stars.")
def packs(c):
    page(c, FULL, 2.55)
    for x, name, words, colour, kind in ((0.9, "face cream", ("chemical-", "free"), FRONT, "tube"),
                                         (5.1, "shampoo", (r"100\,\% ", "natural"), BACK_SIDE, "bottle"),
                                         (9.3, "toothpaste", ("clinically", "tested"), PLUM, "box")):
        front(c, x, 1.75, 3.2, 3.9, name, words, colour, kind)
        for k in range(5):
            star(c, x + 0.5 + 0.55 * k, 0.65)
