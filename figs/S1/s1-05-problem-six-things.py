"""S1, Chapter 5, fig:clr-problem-six-things. Problem: clear, cloudy or dark?"""

from _s1 import card, page, thing
from _s1_05 import picture, sheet

from chb.figlib import FULL, figure

COLOURS = "real"
CARDS = (("jar", "glass", "glass"), ("boot", "rubber", "rubber"), ("sheet", "paper", "baking paper"), ("door", "wood", "wood"), ("window", "glass", "glass"), ("stone", "stone", "stone"))


@figure("s1-05-problem-six-things", size=(FULL, 2.4), kind="drawing",
        alt="Six cards in two rows, each with the word of the material: a jar of glass, a boot of rubber, baking paper on a picture of a cat, a door of wood, a window of glass, and a stone.")
def problem_six_things(c):
    page(c, FULL, 2.4)
    for k, (name, material, word) in enumerate(CARDS):
        x, y = 0.1 + 4.48 * (k % 3), 3.1 - 3.0 * (k // 3)
        a = card(c, x, y, x + 4.3, y + 2.88, word, fill="#FFF6E3")
        if name == "sheet":
            picture(a.sub((-0.1, 0.1), 0.66))
            sheet(a.sub((0.2, 0), 0.66), "baking", 3.0, 3.4)
        else:
            thing(a, name, material)
