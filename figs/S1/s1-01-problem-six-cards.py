"""S1, Chapter 1, fig:cho-problem-six-cards. Problem: six cards, a thing or a material?"""

from _s1 import Art, card, page, thing

from chb.figlib import FULL, figure

COLOURS = "real"
CARDS = (("chair", "wood", "chair"), ("swatch", "metal", "metal"), ("swatch", "rubber", "rubber"), ("pencil", "wood", "pencil"), ("pillow", "cloth", "pillow"), ("swatch", "paper", "paper"))


@figure("s1-01-problem-six-cards", size=(FULL, 2.4), kind="drawing",
        alt="Six cards in two rows, each with its word: a chair, a flat piece of metal, a flat piece of rubber, a pencil, a pillow, and a flat piece of "
            "paper.")
def problem_six_cards(c):
    page(c, FULL, 2.4)
    for k, (name, material, word) in enumerate(CARDS):
        x, y = 0.1 + 4.48 * (k % 3), 3.1 - 3.0 * (k // 3)
        a = card(c, x, y, x + 4.3, y + 2.88, word, fill="#FFF6E3")
        thing(a if name != "swatch" else Art(c, a.at + (0, 0.15), 1.05), name, material)
