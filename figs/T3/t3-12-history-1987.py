"""T3, Chapter 12, fig:gwr-history-1987. Three scenes, drawn as we imagine them: a paper in 1974, a treaty in 1987, a prize in 1995."""

from _t3 import FILL, GONE, GREY, MARK, MASS, ROUND, WATER, page, tint, words
from _t3_12 import SULFUR

from chb.figlib import FULL, figure

def person(c, x, y, s, ink):
    c.circle((x, y + 1.95 * s), 0.3 * s, fill=tint(GREY, 0.7), color="ink", width=1.1)
    c.polygon([(x - 0.5 * s, y), (x - 0.42 * s, y + 1.1 * s), (x - 0.22 * s, y + 1.52 * s), (x + 0.22 * s, y + 1.52 * s), (x + 0.42 * s, y + 1.1 * s), (x + 0.5 * s, y)], fill=tint(ink, 0.65), color="ink", width=1.1)


@figure("t3-12-history-1987", size=(FULL, 2.8), kind="story",
        alt="Three scenes with plain figures without faces. 1974: two people beside a sheet of paper and a spray can. 1987: five "
            "people round a long table with a sheet on it. 1995: three people, and a round medal.")
def views(c):
    page(c, FULL, 2.8)
    for x0, x1, year, name in ((0.3, 4.1, "1974", "a paper"), (4.8, 8.7, "1987", "a treaty"), (9.4, 13.2, "1995", "a prize")):
        c.segment((x0, 1.9), (x1, 1.9), color=GREY, width=1.2)
        words(c, (x0 + x1) / 2, 1.35, year, size="normalsize")
        words(c, (x0 + x1) / 2, 0.8, name, colour="mutedtext")
    person(c, 0.95, 1.9, 1.2, MASS)
    person(c, 3.45, 1.9, 1.2, SULFUR)
    c.polygon([(1.75, 3.1), (2.65, 3.1), (2.65, 4.3), (1.75, 4.3)], fill="white", color="ink", width=1.1, layer=MARK)
    for i in range(4):
        c.segment((1.9, 4.05 - 0.23 * i), (2.5, 4.05 - 0.23 * i), color=GREY, width=1, layer=MARK)
    c.polygon([(2.0, 1.92), (2.4, 1.92), (2.4, 2.65), (2.28, 2.75), (2.12, 2.75), (2.0, 2.65)], fill=tint(WATER, 0.6), color=WATER, width=1, layer=FILL)
    c.segment((2.2, 2.75), (2.2, 2.9), color=WATER, width=2.4)
    for k in range(5):
        person(c, 5.2 + 0.78 * k, 2.75, 0.8, (MASS, GONE, ROUND, WATER, SULFUR)[k])
    c.polygon([(4.95, 2.75), (8.55, 2.75), (8.55, 2.95), (4.95, 2.95)], fill=tint(GONE, 0.6), color=GONE, width=1, layer=MARK)
    for x in (5.2, 8.3):
        c.segment((x, 1.9), (x, 2.75), color=GONE, width=2.4)
    c.polygon([(6.45, 3.0), (7.05, 3.0), (6.98, 3.2), (6.52, 3.2)], fill="white", color="ink", width=0.9, layer=MARK)
    for k, ink in enumerate((MASS, SULFUR, ROUND)):
        person(c, 10.1 + 1.2 * k, 1.9, 1.05, ink)
    c.circle((11.3, 5.5), 0.45, fill=tint("#B8860B", 0.5), color="#8F6B00", width=1.4)
    c.circle((11.3, 5.5), 0.3, color="#8F6B00", width=0.8)
