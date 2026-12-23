"""E1, Chapter 8, fig:lau-four-enzymes. The four enzymes of the box as a table with a small picture of what each cuts."""

from _e1 import FAT, page, tail
from _e1_08 import STRUT, beads, rings

from chb.figlib import FULL, figure

ROWS = (("protease", "proteins", "blood, egg, grass, sweat"), ("amylase", "starch", "pudding, noodles, sauce"), ("lipase", "fats", "butter, oil, lipstick"),
        ("cellulase", "cellulose", "loose fuzz of old cotton"))


@figure("e1-08-four-scissors", size=(FULL, 2.0), kind="drawing",
        alt="A table. Protease cuts proteins: blood, egg, grass, sweat. Amylase cuts starch: pudding, noodles, sauce. Lipase cuts fats: butter, oil, lipstick. "
            "Cellulase cuts cellulose: the loose fuzz of old cotton.")
def four(c):
    page(c, FULL, 2.0)
    xs = (0.2, 2.6, 4.9, 8.9)
    for x, t in zip(xs, ("enzyme", "it cuts", "what it looks like", "where you meet it"), strict=True):
        c.text((x, 4.75), STRUT + t, pos="right", gap=0, color="mutedtext")
    for y in (5.03, 4.45, 0.1):
        c.segment((0.1, y), (13.35, y), width=0.6)
    for k, (name, what, where) in enumerate(ROWS):
        y = 3.93 - 1.08 * k
        for x, t in ((xs[0], name), (xs[1], what), (xs[3], where)):
            c.text((x, y), STRUT + t, pos="right", gap=0)
        if k == 0:
            beads(c, [(5.05 + 0.27 * i, y + 0.12 * (-1) ** (i // 2)) for i in range(12)])
        elif k == 1:
            rings(c, (5.1, y), 7, wave=0.18)
        elif k == 2:
            c.path([(5.2, y - 0.33), (5.2, y + 0.33)], color=FAT, width=2.6)
            for s in (-0.33, 0, 0.33):
                tail(c, (5.2, y + s), 0, 2.4, 16, 0.05, colour=FAT)
        else:
            for s in (-0.2, 0.2):
                rings(c, (5.1 + 0.2 * (s > 0), y + s), 7, r=0.16, colour="#6B7280")
