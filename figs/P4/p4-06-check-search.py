"""P4, Chapter 6, fig:nev-check-search. Three stories and three tests, without lines between them."""

from _p4_06 import FORWARD, FULL, HIDDEN, card, lines, page, tint

from chb.figlib import figure

STORIES = (("The first step sets something free,", "and it can go back."), ("The hidden substance takes in", "red light."),
           ("A molecule swaps a part", "and is not lost."))
TESTS = (("put in heavy atoms",), ("give a flash and watch",), ("add some of the product",))


@figure("p4-06-check-search", size=(FULL, 2.1), kind="map",
        alt="Left, three cards with stories: the first step sets something free and can go back; the hidden substance takes in red light; a molecule swaps a part and is not "
            "lost. Right, three cards with tests: put in heavy atoms; give a flash and watch; add some of the product. No lines join them.")
def search(c):
    page(c, FULL, 2.1)
    for i in range(3):
        y = 3.75 - 1.72 * i
        card(c, 0.2, y, 7.0, y + 1.4, color=HIDDEN, fill=tint(HIDDEN, 0.93))
        lines(c, 1.0, y + 0.94, *STORIES[i], step=0.48)
        c.label((0.6, y + 0.7), "abc"[i], pos="center", color=HIDDEN)
        card(c, 8.6, y, 13.2, y + 1.4, color=FORWARD, fill=tint(FORWARD, 0.93))
        c.text((9.4, y + 0.7), TESTS[i][0], pos="right", gap=0)
        c.label((9.0, y + 0.7), str(i + 1), pos="center", color=FORWARD)
        c.point((7.25, y + 0.7), r=2)
        c.point((8.35, y + 0.7), r=2)
