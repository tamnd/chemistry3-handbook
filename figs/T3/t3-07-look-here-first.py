"""T3, Chapter 7, fig:cgr-look-here-first. Three questions as three arrows on one bottle."""

from _t3 import GONE, ROUND, arrow, page, words
from _t3_07 import YOUNG, bottle, ground

from chb.figlib import FULL, figure


@figure("t3-07-look-here-first", size=(FULL, 3.2), kind="drawing",
        alt="A bottle in the middle. An arrow from the left asks from where the carbon comes. An arrow from below asks how much "
            "sugar, land and fuel it took. An arrow to the right asks where it goes.")
def views(c):
    page(c, FULL, 3.2)
    bottle(c, 6.7, 3.1, 4.5)
    arrow(c, [(3.5, 5.2), (5.6, 5.2)], colour=YOUNG, width=2)
    words(c, 1.9, 5.9, "1", colour=YOUNG)
    words(c, 1.9, 5.45, "from where?", colour=YOUNG)
    words(c, 1.9, 4.85, ["last year's air,", "or a rock"])
    arrow(c, [(6.7, 1.9), (6.7, 3.0)], colour=GONE, width=2)
    words(c, 6.7, 1.55, "2   how much did it take?", colour=GONE)
    words(c, 6.7, 1.05, "sugar, land, fuel")
    arrow(c, [(7.8, 5.2), (9.9, 5.2)], colour=ROUND, width=2)
    words(c, 11.6, 5.9, "3", colour=ROUND)
    words(c, 11.6, 5.45, "where to?", colour=ROUND)
    words(c, 11.6, 4.85, ["air, ground, sea,", "or a new bottle"])
