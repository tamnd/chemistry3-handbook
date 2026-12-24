"""P6, Chapter 1, fig:thr-two-dice-table. The 36 ways of two dice, in a table and on the piles of their sums."""

from _p6_01 import Counter, FULL, GREY, MANY, ODD, SMALL, WAY, page, rect, words

from chb.figlib import figure

A = 0.63


@figure("p6-01-two-dice-table", size=(FULL, 2.5), kind="graph",
        alt="Left: a table of six by six squares, one for each way of a blue and a red die; the six ways with the "
            "sum 7 lie on a diagonal and are shaded. Right: the same 36 squares as piles above the sums 2 to 12, "
            "with heights 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1.")
def f(c):
    page(c, FULL, 2.5)
    piles = Counter(b + r for b in range(1, 7) for r in range(1, 7))
    assert [piles[s] for s in range(2, 13)] == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1] and sum(piles.values()) == 36


    def way(x, y, b, r):
        seven = b + r == 7
        rect(c, x, y, x + A, y + A, color=MANY if seven else GREY, fill=MANY if seven else None, k=0.75, width=0.8 if seven else 0.5)
        c.text((x + 0.30 * A, y + A / 2), f"{b}", pos="center", color=WAY, size=SMALL, tick=True)
        c.text((x + 0.70 * A, y + A / 2), f"{r}", pos="center", color=ODD, size=SMALL, tick=True)


    for b in range(1, 7):
        for r in range(1, 7):
            way(0.55 + (b - 1) * A, 0.95 + (r - 1) * A, b, r)
    words(c, 0.55 + 3 * A, 0.45, "blue die", color=WAY)
    words(c, 0.55 + 3 * A, 5.35, "red die goes up", color=ODD)
    c.arrow((0.3, 1.0), (0.3, 4.9), color=ODD)
    c.arrow((4.55, 2.8), (5.35, 2.8), color=GREY)
    high = Counter()
    for b in range(1, 7):
        for r in range(1, 7):
            s = b + r
            way(5.75 + (s - 2) * (A + 0.05), 0.95 + high[s] * A, b, r)
            high[s] += 1
    for s in range(2, 13):
        c.text((5.75 + (s - 2) * (A + 0.05) + A / 2, 0.95), f"{s}", pos="below", size=SMALL, tick=True)
    words(c, 5.75 + 5.5 * (A + 0.05), 0.2, "sum of the two dice")
    words(c, 9.6 + 1.6, 5.35, "six ways for the 7", color=MANY)
