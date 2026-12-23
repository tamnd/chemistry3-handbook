"""S1, Chapter 1, fig:cho-problem-silly-things. Problem: four things of the wrong material."""

from _s1 import card, page, thing

from chb.figlib import FULL, figure

COLOURS = "real"
SILLY = (("window", "wood"), ("pillow", "stone"), ("boot", "paper"), ("umbrella", "wool"))


@figure("s1-01-problem-silly-things", size=(FULL, 1.75), kind="drawing",
        alt="Four silly things. A window with wood in place of glass. A pillow of grey stone. A boot of white paper with blue lines. An umbrella of pink "
            "wool.")
def problem_silly_things(c):
    page(c, FULL, 1.75)
    for k, (name, material) in enumerate(SILLY):
        x = 0.1 + 3.36 * k
        thing(card(c, x, 0.05, x + 3.2, 4.4, name, fill="#FFF6E3"), name, material)
