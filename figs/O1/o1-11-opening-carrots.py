"""O1, Chapter 11, fig:cjg-opening. Grated carrot in water and in oil after an hour, as we expect it. A drawing."""

from _o1_11 import OILY, WATER, glass, page, words

from chb.figlib import FULL, figure

H = 2.35
COLOURS = "real"


@figure("o1-11-opening-carrots", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two drawn glasses with grated carrot at the bottom. In the left one is water, which is nearly clear. In the right one is "
            "oil, which is orange.")
def carrots(c):
    page(c, FULL, H)
    c.segment((1.6, 1.05), (11.9, 1.05), color="muted", width=0.8)
    glass(c, 4.1, 1.1, 2.9, 4.0, WATER, shreds=46, seed=3)
    glass(c, 9.4, 1.1, 2.9, 4.0, OILY, shreds=46, seed=8)
    words(c, 4.1, 0.55, "in water for an hour")
    words(c, 9.4, 0.55, "in oil for an hour")
