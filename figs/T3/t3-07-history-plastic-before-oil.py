"""T3, Chapter 7, fig:cgr-history-plastic-before-oil. Three things that were made before plastics came from oil."""

from _t3 import FILL, GREY, MARK, ROUND, page, tint, words
from _t3_07 import STALK

from chb.figlib import FULL, figure


@figure("t3-07-history-plastic-before-oil", size=(FULL, 3.0), kind="story",
        alt="Three panels. A comb of horn, from an animal, before 1870. A film of celluloid, from the cellulose of plants, name "
            "from 1872. A button of milk plastic, shown in Paris in 1900.")
def views(c):
    page(c, FULL, 3.0)
    for x, year, name, src in ((2.3, "before 1870", "a comb of horn", "from an animal"), (6.75, "from 1872", "celluloid", "from plants"), (11.2, "from 1900", "a button of milk plastic", "from milk")):
        words(c, x, 7.1, year, colour="mutedtext")
        words(c, x, 1.9, name)
        words(c, x, 1.3, src, colour="mutedtext")
    for x in (4.5, 9.0):
        c.segment((x, 0.9), (x, 7.2), color="light", width=0.8)
    c.polygon([(0.9, 4.9), (3.7, 4.9), (3.7, 5.6), (0.9, 5.6)], fill=tint(STALK, 0.45), color=STALK, width=1.0, layer=FILL)
    for i in range(15):
        x = 0.9 + i * 0.19
        c.polygon([(x, 3.5 if 0 < i < 14 else 3.4), (x + 0.12, 3.5 if 0 < i < 14 else 3.4), (x + 0.12, 4.9), (x, 4.9)], fill=tint(STALK, 0.45), color=STALK, width=0.6, layer=FILL)
    c.polygon([(4.95, 3.5), (8.55, 3.5), (8.55, 5.5), (4.95, 5.5)], fill=tint(GREY, 0.45), color=GREY, width=1.0, layer=FILL)
    for i in range(12):
        for y in (3.62, 5.22):
            c.polygon([(5.05 + 0.29 * i, y), (5.2 + 0.29 * i, y), (5.2 + 0.29 * i, y + 0.16), (5.05 + 0.29 * i, y + 0.16)], fill="white", color=None, layer=MARK)
    for i in range(3):
        c.polygon([(5.05 + 1.15 * i, 3.95), (6.15 + 1.15 * i, 3.95), (6.15 + 1.15 * i, 5.05), (5.05 + 1.15 * i, 5.05)], fill="white", color=GREY, width=0.7, layer=MARK)
    c.circle((11.2, 4.5), 1.15, fill=tint(ROUND, 0.7), color=ROUND, width=1.2, layer=FILL)
    c.circle((11.2, 4.5), 0.8, fill=tint(ROUND, 0.82), color=ROUND, width=0.7, layer=FILL)
    for a in (-0.25, 0.25):
        for b in (-0.25, 0.25):
            c.circle((11.2 + a, 4.5 + b), 0.11, fill="white", color=ROUND, width=0.8, layer=MARK)
