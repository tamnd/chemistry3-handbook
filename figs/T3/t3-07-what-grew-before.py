"""T3, Chapter 7, fig:cgr-what-grew-before. Two fields of cane, and what stood on them before."""

from _t3 import FILL, GONE, page, ruler, square, words
from _t3_07 import STALK, cane, ground, random, tree

from chb.figlib import FULL, figure


@figure("t3-07-what-grew-before", size=(FULL, 3.4), kind="drawing",
        alt="Left: before, an old field; now, cane. Nothing went to the air. Right: before, a forest; now, the same cane, and "
            "twelve squares of 40 tonnes of carbon dioxide, 480 tonnes together, went to the air.")
def views(c):
    page(c, FULL, 3.4)
    words(c, 0.2, 8.1, "before", pos="right", colour="mutedtext")
    words(c, 0.2, 3.65, "now", pos="right", colour="mutedtext")
    for x0, x1, name in ((0.3, 6.2, "an old field"), (7.2, 13.1, "a forest")):
        ground(c, x0, x1, 5.2)
        ground(c, x0, x1, 1.2)
        words(c, (x0 + x1) / 2, 4.65, name)
        words(c, (x0 + x1) / 2, 0.65, "cane")
        for i in range(9):
            cane(c, x0 + 0.45 + i * (x1 - x0 - 0.9) / 8, 1.2, 2.0, seed=i + 1)
    rnd = random.Random(4)
    for i in range(16):
        x = 0.55 + i * 0.36
        for s in (-1, 0, 1):
            c.segment((x, 5.2), (x + s * 0.07, 5.2 + 0.5 + rnd.uniform(-0.06, 0.06)), color=STALK, width=0.9, layer=FILL)
    for i in range(5):
        tree(c, 7.75 + i * 0.68, 5.2, 1.9 + 0.35 * (i % 2))
    D = 480
    assert D / 40 == 12
    for i in range(12):
        square(c, 11.35 + 0.42 * (i % 4), 5.75 + 0.42 * (i // 4), 0.42, GONE, hatch=True)
    words(c, 12.2, 7.5, ["480 t CO₂", "to the air"], colour=GONE)
    words(c, 3.2, 6.6, "0 t to the air", colour=GONE)
    ruler(c, 8.9, 3.4, "40 t of CO₂", a=0.42)
