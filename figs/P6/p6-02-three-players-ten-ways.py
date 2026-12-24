"""P6, Chapter 2, fig:bol-three-players. Every way to share three squares among three marked players."""

from _p6_02 import FULL, GREY, MANY, WAY, named, page, pile, rect, words

from chb.figlib import figure


@figure("p6-02-three-players-ten-ways", size=(FULL, 2.95), kind="drawing",
        alt="Four columns. The first player has nothing in four ways, one square in three ways, two squares in two "
            "ways and all three squares in one way.")
def f(c):
    page(c, FULL, 2.95)
    sorts = [[(a, b, 3 - a - b) for b in range(3 - a, -1, -1)] for a in range(4)]
    assert [len(s) for s in sorts] == [4, 3, 2, 1]
    for a, rows in enumerate(sorts):
        x = 0.55 + 3.35 * a
        words(c, x + 1.15, 7.05, ("first has none", "first has 1", "first has 2", "first has 3")[a])
        for j, way in enumerate(rows):
            y = 5.55 - 1.25 * j
            rect(c, x, y - 0.12, x + 2.3, y + 0.92, color=GREY, width=0.6)
            for i, n in enumerate(way):
                named(c, x + 0.4 + 0.75 * i, y + 0.14, "ABC"[i], r=0.18, color=WAY if i == 0 else GREY)
                pile(c, x + 0.4 + 0.75 * i, y + 0.38, n, a=0.16, across=2)
        words(c, x + 1.15, 0.55, f"{len(rows)} way" + "s" * (len(rows) > 1), color=MANY)
