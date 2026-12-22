"""F2, Chapter 13, fig:was-lab-shelf-map. An invented cupboard as a map of circles, before and after the adult moved one bottle."""

from _f2_01 import HOT, WOOD, number
from _f2_13_store import GOOD, STEEL, tint, words

from chb.figlib import FULL, figure

LOWER, UPPER = (1, 2, 3, 4), (5, 6, 7)
NAMES = ("1 dish soap", "2 toilet cleaner", "3 limescale remover", "4 window cleaner", "5 washing powder", "6 floor wax", "7 stain remover")


def board(c, x0, x1, y, name, items, ring=(), step=1.05):
    c.rounded_rect(x0, y - 0.48, x1, y + 0.48, 0.06, fill=tint(WOOD, 0.9), color=WOOD, width=1.4)
    words(c, (x0 + x1) / 2, y - 0.75, name, color="muted", size="scriptsize")
    spots = {n: (x0 + 0.62 + step * i, y) for i, n in enumerate(items)}
    for n, p in spots.items():
        if n in ring:
            c.circle(p, 0.38, color=HOT, width=1.8)
        number(c, p, n, STEEL, r=0.27)
    return spots


@figure("f2-13-lab-shelf-map", size=(FULL, 2.75), kind="map",
        alt="Two maps with numbered circles for products. Before: on the lower board stand 1, 2, 3 and 4, and number 2 has a red ring. Three lines join it to 1, 3 and 4. On the upper board stand 5, 6 and 7. "
            "After: number 2 stands without company in another cupboard with a lock, the others stand as before, and there is no line. Below is the list of names, for example 2 toilet cleaner.")
def shelf_map(c):
    c.view(0, 13.4, 0, 6.0)
    words(c, 2.4, 5.7, "before", color="ink")
    words(c, 9.6, 5.7, "after", color=GOOD)
    board(c, 0.2, 4.6, 4.65, "upper board", UPPER)
    low = board(c, 0.2, 4.6, 2.6, "lower board", LOWER, ring=(2,))
    a = low[2]
    for n, up in ((1, 0.62), (3, 0.62), (4, 0.85)):
        b = low[n]
        c.path([(a[0], a[1] + 0.38), ((a[0] + b[0]) / 2, a[1] + up), (b[0], b[1] + 0.27)], color=HOT, width=1.3, smooth=True)
    c.arrow((5.0, 3.6), (6.2, 3.6), color=GOOD, width=1.8)
    words(c, 5.6, 4.15, ["the adult", "moves one"], color=GOOD, size="scriptsize")
    board(c, 6.6, 11.0, 4.65, "upper board", UPPER)
    c.rounded_rect(6.6, 2.12, 11.0, 3.08, 0.06, fill=tint(WOOD, 0.9), color=WOOD, width=1.4)
    words(c, 8.8, 1.85, "lower board", color="muted", size="scriptsize")
    for n, x in ((1, 7.22), (3, 9.32), (4, 10.37)):
        number(c, (x, 2.6), n, STEEL, r=0.27)
    board(c, 11.9, 13.2, 3.6, "", (2,), ring=(2,))
    words(c, 12.55, 2.72, ["another", "cupboard", "with a lock"], color="muted", size="scriptsize", step=0.34)
    for i, name in enumerate(NAMES):
        words(c, 0.2 + 3.35 * (i % 4), 0.95 - 0.5 * (i // 4), name, pos="right", size="scriptsize", color=HOT if i == 1 else "ink")
