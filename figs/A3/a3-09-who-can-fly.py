"""A3, Chapter 9, fig:clm-who-can-fly. Twelve substances, sorted by the way that suits them."""

from _a3_09 import EXTRA, FIRST, GREY, box, page, words
from chb.figlib import FULL, figure

H = 3.4


@figure("a3-09-who-can-fly", size=(FULL, H), kind="drawing",
        alt="A table with three columns. Flies in a warm oven: air, the scents of bananas, 142 degrees, apples, 171 degrees, oranges, 178 degrees, "
            "and lemons, 229 degrees. Either way: water, caffeine, benzoic acid. Goes with a liquid: sugar, table salt, quinine, a food colour, each "
            "with its reason.")
def draw(c):
    page(c, FULL, H)
    cols = ((0.2, "flies in an oven", EXTRA, (("air", "is a gas"), ("scent of bananas", "142 °C"), ("scent of apples", "171 °C"),
              ("scent of oranges", "178 °C"), ("scent of lemons", "229 °C"))),
            (4.65, "either way", GREY, (("water", "100 °C"), ("caffeine", "178 °C, from the solid"), ("benzoic acid", "249 °C"))),
            (9.1, "goes with a liquid", FIRST, (("sugar", "breaks up first"), ("table salt", "1465 °C"), ("quinine", "breaks up at its melting"),
              ("a food colour", "is a salt"))))
    for x, name, ink, rows in cols:
        box(c, x, 0.2, x + 4.15, 7.5, ink, 0.94, 1.1)
        words(c, x + 2.08, 8.05, name, ink)
        for j, (a, b) in enumerate(rows):
            words(c, x + 0.25, 7.0 - 1.4 * j, a, pos="right")
            words(c, x + 0.25, 6.52 - 1.4 * j, b, "mutedtext", "right")
