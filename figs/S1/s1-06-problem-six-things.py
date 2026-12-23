"""S1, Chapter 6, fig:flo-problem-six-things. Six things on cards: float or sink?"""

from _s1 import card, page, thing

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-problem-six-things", size=(FULL, 3.1), kind="drawing",
        alt="Six cards: a wooden chair, a stone, a ball, a metal spoon, a wooden door and a closed plastic bottle.")
def problem_six_things(c):
    page(c, FULL, 3.1)
    for k, (n, m) in enumerate((("chair", "wood"), ("stone", "stone"), ("ball", "plastic"), ("spoon", "metal"), ("door", "wood"), ("bottle", "plastic"))):
        x, y = 0.05 + 4.48 * (k % 3), 3.95 - 3.9 * (k // 3)
        thing(card(c, x, y, x + 4.35, y + 3.8, fill="#FFF6E3"), n, m)
