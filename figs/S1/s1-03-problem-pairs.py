"""S1, Chapter 3, fig:fee-problem-pairs. Six things, and always two feel alike."""

from _s1 import card, page, thing
from _s1_03 import bark, rough_stone, tile

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-03-problem-pairs", size=(FULL, 2.7), kind="drawing",
        alt="Six cards in two rows: a pillow, a piece of bark and a tile that shines. Under them a plate that shines, a sponge, and a stone with many corners.")
def pairs(c):
    page(c, FULL, 2.7)
    for k in range(6):
        x, y = 0.05 + 4.5 * (k % 3), 3.47 - 3.42 * (k // 3)
        a = card(c, x, y, x + 4.36, y + 3.3)
        if k == 0:
            thing(a.sub((0, 0.5)), "pillow", "cloth")
        elif k == 1:
            bark(a, -1.1, 0.15, 1.1, 2.4)
        elif k == 2:
            tile(a, -1.1, 0.15, 1.1, 2.35)
        elif k == 3:
            thing(a.sub((0, 0.15), 1.2), "plate", "pottery")
            for t, w in ((0.0, 3.2), (0.28, 1.6)):
                a.stroke([(-0.25 + t, 1.0), (0.05 + t, 1.5)], "#C9DDF2", w, soft=False)
        elif k == 4:
            thing(a.sub((0, 0.5)), "sponge", "sponge")
        else:
            rough_stone(a.sub((0, 0.45)))
