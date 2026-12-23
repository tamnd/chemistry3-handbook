"""E1, Chapter 7, fig:bak-cold-night-dough. One dough that is ready in two hours or in the morning, as a scheme."""

from itertools import pairwise

from _e1_07 import dough, page

from chb.figlib import BACK, FULL, figure, tint

H = 3.02
WARM, COLD = "#B45309", "#1D4ED8"
FAST = ((3.4, 1.0, "start"), (6.0, 1.6, "1 hour"), (8.6, 2.2, "2 hours"))
SLOW = ((3.4, 1.0, "evening"), (6.0, 1.3, "at night"), (8.6, 1.4, "morning"), (11.9, 2.2, "1 hour later"))


@figure("e1-07-cold-night-dough", size=(FULL, H), kind="story",
        alt="Two rows of glasses with dough. In the upper row, in the warm kitchen, the dough climbs from the start over one hour to two hours. In the lower row it hardly "
            "climbs from the evening to the morning in the fridge, and in one more hour in the kitchen it reaches the same height as the upper one.")
def cold_night_dough(c):
    page(c, FULL, H, 0.43)
    for box, colour in (((2.1, 4.7, 9.9, 8.3), WARM), ((2.1, 0.3, 9.9, 4.0), COLD), ((10.5, 0.3, 13.3, 4.0), WARM)):
        c.path([(box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])], closed=True, color=None, fill=tint(colour, 0.9), layer=BACK)
    c.text((0.05, 6.5), "kitchen", pos="right", gap=0, color=WARM)
    c.text((0.05, 2.1), "fridge", pos="right", gap=0, color=COLD)
    c.text((11.9, 4.3), "kitchen", color=WARM)
    for y, row in ((5.4, FAST), (1.0, SLOW)):
        for i, (x, level, words) in enumerate(row):
            dough(c, x, y, 1.7, 2.6, level, n=14 + 3 * i, seed=3 + i, r=(0.05 * level ** 0.6, 0.12 * level))
            c.text((x, y - 0.38), words)
        for (x, *_), (z, *_) in pairwise(row):
            c.path([(x + 1.0, y + 0.8), (z - 1.0, y + 0.8)], color="ink", width=0.8, arrow="->")
