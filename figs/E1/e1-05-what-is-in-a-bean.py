"""E1, Chapter 5, fig:tea-in-a-bean. Where 100 g of roasted coffee go when the powder stands in water to the end (Liang and co-authors 2021)."""

from _e1_05 import COFFEE, CREMA, GREY, page, quad, say, tint

from chb.figlib import FULL, figure

PARTS = ((21, "in the drink", COFFEE), (9, "could dissolve, stays", CREMA), (70, "does not dissolve", GREY))
assert sum(p for p, _, _ in PARTS) == 100


@figure("e1-05-what-is-in-a-bean", size=(FULL, 1.3), kind="graph",
        alt="A bar for 100 g of roasted coffee: about 21 g get into the drink, about 9 g could dissolve and stay in the wet powder, and about 70 g do not dissolve.")
def bean(c):
    page(c, FULL, 1.3)
    x, k = 0.1, 0.1325
    for p, words, colour in PARTS:
        quad(c, x, 1.35, x + k * p, 2.45, fill=tint(colour, 0.35 if colour == COFFEE else 0.6), colour=colour)
        say(c, x + k * p / 2, 1.9, f"{p} g", "white" if colour == COFFEE else "ink")
        x += k * p
    say(c, 0.1, 2.85, "in the drink", pos="right")
    say(c, 0.1 + k * 21, 0.9, "could dissolve, and stays in the powder", pos="right")
    say(c, 0.1 + k * 65, 2.85, "wall, which does not dissolve")
    say(c, 0.1, 0.3, "100 g of roasted coffee, in round numbers", "mutedtext", "right")
