"""T1, Chapter 3, Section 5. Three boxes for a milk powder, and what is free at each line. The program counts and solves."""

from _t1 import arrow, dotted_box, page, words
from _t1_03 import block, free

from chb.figlib import FULL, figure

H = 2.75
# at each line: (empty numbers, new balances)
FREE = {"boil": (2, 2), "dry": (3, 2), "mix": (4, 3), "whole": (5, 3)}
assert [a - b for a, b in FREE.values()] == [0, 1, 1, 2]
THICK = 130 / 0.45
POWDER = 130 / 0.96
assert [f"{v:.1f}" for v in (THICK, 1000 - THICK, POWDER, THICK - POWDER, POWDER + 65)] == ["288.9", "711.1", "135.4", "153.5", "200.4"]


@figure("t1-03-which-line-first", size=(FULL, H), kind="drawing",
        alt="Three boxes in a row: boil down, dry, mix. 1000 kg of milk with 13 percent of dry stuff come in. Between the first two boxes the stream has 45 percent and no mass, between the next two 96 percent and no mass. Water leaves the first two boxes at the top. 65 kg of sugar enter the mixer from below, and a powder without numbers leaves. In a ring at each dotted line stands what is free: 0 at the first box, 1 at the dryer, 1 at the mixer, 2 at the line round the whole.")
def way(c):
    page(c, FULL, H)
    y = 3.35
    xs = (3.7, 7.35, 10.7)
    for x, t, w in zip(xs, ("boil down", "dry", "mix"), (1.7, 1.2, 1.2)):
        block(c, x, y, t, w=w)
        dotted_box(c, x - w / 2 - 0.25, y - 0.9, x + w / 2 + 0.25, y + 0.9)
    arrow(c, [(0.1, y), (2.85, y)])
    arrow(c, [(4.55, y), (6.75, y)])
    arrow(c, [(7.95, y), (10.1, y)])
    arrow(c, [(11.3, y), (13.4, y)])
    for x in xs[:2]:
        arrow(c, [(x, y + 0.6), (x, 6.35)], "gone")
        words(c, x + 0.2, 5.95, "water ?", pos="right")
    arrow(c, [(xs[2], 0.25), (xs[2], y - 0.6)])
    words(c, xs[2] + 0.2, 0.45, "65 kg of sugar", pos="right")
    words(c, 0.99, y + 0.6, ["1000 kg", "of milk"])
    words(c, 0.99, y - 0.4, "13 percent")
    words(c, 5.65, y + 0.3, "? kg")
    words(c, 5.68, y - 0.95, "45 percent")
    words(c, 9.03, y + 0.3, "? kg")
    words(c, 9.03, y - 0.95, "96 percent")
    words(c, 12.75, y + 0.3, "? kg")
    dotted_box(c, 2.12, 1.0, 12.1, 5.45)
    for x, k in zip((2.75, 6.6, 9.95), ("boil", "dry", "mix")):
        free(c, x, y + 0.95, FREE[k][0] - FREE[k][1])
    free(c, 2.27, 5.35, FREE["whole"][0] - FREE["whole"][1])
    words(c, 2.3, 1.35, "ring: what is still free at this line", pos="right", colour="mutedtext")
