"""E1, How to use this book, fig:e1-three-paths. Three ways through the fourteen chapters."""

from _e1 import page
from _e1_00 import COLOUR, NAMES
from _e1_ideas import STRUT

from chb.figlib import FILL, FULL, figure, tint

PATHS = (("from morning to evening: the whole book", tuple(range(1, 15))), ("I have a small child in the house", (9, 13, 12, 8, 3)),
         ("I want to measure something", (1, 6, 9, 5, 14)))
W, H, GAP = 1.58, 0.98, 0.32


def chip(c, x, y, n):
    c.rounded_rect(x, y, x + W, y + H, 0.12, color=COLOUR[n], width=0.9, fill=tint(COLOUR[n], 0.88), layer=FILL)
    c.text((x + W / 2, y + 0.69), STRUT + str(n), color=COLOUR[n])
    c.text((x + W / 2, y + 0.27), STRUT + NAMES[n], size="footnotesize")


@figure("e1-00-three-paths", size=(FULL, 2.75), kind="map",
        alt="Three rows of boxes with arrows. From morning to evening: Chapters 1 to 14 in their order, in two lines. I have a small child in the house: 9 limescale and the "
            "cupboard, 13 labels, 12 medicines, 8 laundry, 3 teeth. I want to measure something: 1 soap, 6 pans, 9 limescale, 5 coffee and tea, 14 one day.")
def paths(c):
    page(c, FULL, 2.75)
    y = 6.65
    for title, chapters in PATHS:
        c.text((0.1, y), STRUT + title, pos="right", gap=0)
        for k, n in enumerate(chapters):
            row, col = divmod(k, 7)
            x, z = 0.1 + col * (W + GAP), y - 1.35 - row * (H + 0.3)
            chip(c, x, z, n)
            if col < 6 and k + 1 < len(chapters):
                c.arrow((x + W + 0.05, z + H / 2), (x + W + GAP - 0.05, z + H / 2), color="muted", width=1.0)
        y -= 1.95 + (len(chapters) - 1) // 7 * (H + 0.3)
