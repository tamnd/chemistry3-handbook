"""S1, Chapter 1, fig:cho-thing-or-material. Six cards to sort: three things and three materials."""

from _s1 import Art, card, page, thing

from chb.figlib import FULL, figure

COLOURS = "real"
CARDS = (("cup", "pottery", "cup"), ("swatch", "wool", "wool"), ("boot", "rubber", "boot"), ("swatch", "wood", "wood"), ("swatch", "glass", "glass"), ("umbrella", "cloth", "umbrella"))


@figure("s1-01-thing-or-material", size=(FULL, 2.4), kind="drawing",
        alt="Six cards in two rows. A cup, a flat piece of pink wool, a rubber boot, a flat piece of wood, a flat piece of glass, and an umbrella. Each card has its word.")
def thing_or_material(c):
    page(c, FULL, 2.4)
    for k, (name, material, word) in enumerate(CARDS):
        x, y = 0.1 + 4.48 * (k % 3), 3.1 - 3.0 * (k // 3)
        a = card(c, x, y, x + 4.3, y + 2.88, word, fill="#FFF6E3")
        thing(a if name != "swatch" else Art(c, a.at + (0, 0.15), 1.05), name, material)
