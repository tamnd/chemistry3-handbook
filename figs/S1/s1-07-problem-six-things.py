"""S1, Chapter 7, fig:stk-problem-six-things. Problem: pull or no pull?"""

from _s1 import card, page, thing
from _s1_07 import can

from chb.figlib import FULL, figure

COLOURS = "real"
CARDS = (("book", "paper", "paper"), ("pan", "metal", "iron"), ("chair", "wood", "wood"), ("can", "metal", "steel"), ("bucket", "plastic", "plastic"), ("stone", "stone", "stone"))


@figure("s1-07-problem-six-things", size=(FULL, 2.4), kind="drawing",
        alt="Six cards in two rows, each with the word of the material: a book of paper, a pan of iron, a chair of wood, a can of steel, a bucket of plastic, and a stone.")
def problem_six_things(c):
    page(c, FULL, 2.4)
    for k, (name, material, word) in enumerate(CARDS):
        x, y = 0.1 + 4.48 * (k % 3), 3.1 - 3.0 * (k // 3)
        a = card(c, x, y, x + 4.3, y + 2.88, word, fill="#FFF6E3")
        if name == "can":
            can(a.sub(s=0.95), "steel")
        else:
            thing(a.sub((-0.4 if name == "pan" else 0, 0)), name, material)
