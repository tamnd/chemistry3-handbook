"""P6, Chapter 1, fig:thr-lab-twenty. The twenty throws of the random digits as crosses, and the expected numbers as bars."""

from _p6_01 import Counter, FILL, FULL, MANY, WAY, chance, page, pl, rect, words

from chb.figlib import figure


@figure("p6-01-lab-twenty-throws", size=(FULL, 2.7), kind="graph",
        alt="Crosses in piles above the number of dots from 8 to 20 for twenty throws made by a program, and bars "
            "for the numbers that the count expects, highest at 15 with almost 3 throws.")
def f(c):
    page(c, FULL, 2.7)
    got = Counter((13, 10, 18, 13, 14, 12, 12, 15, 17, 20, 15, 14, 17, 15, 17, 8, 16, 17, 16, 16))
    assert sum(got.values()) == 20 and sum(k * n for k, n in got.items()) == 295 and got[15] == 3
    f = pl.Frame(c, (5, 25), (0, 5), box=(1.3, 1.35, 12.6, 5.7))
    f.axes("", "", xticks=range(6, 25, 2), yticks=range(6), grid=False, over=0.2)
    words(c, 6.95, 0.35, "number of dots in a throw of 30 squares")
    words(c, 1.3, 6.15, "throws", pos="right")
    for k in range(6, 25):
        e = 20 * chance(30, k)
        (x0, y0), (x1, y1) = f(k - 0.42, 0), f(k + 0.42, e)
        rect(c, x0, y0, x1, y1, color=MANY, fill=MANY, k=0.85, width=0.6, layer=FILL)
        for j in range(got[k]):
            x, y = f(k, j + 0.5)
            c.segment((x - 0.13, y - 0.17), (x + 0.13, y + 0.17), color=WAY, width=1.6)
            c.segment((x - 0.13, y + 0.17), (x + 0.13, y - 0.17), color=WAY, width=1.6)
    words(c, 9.7, 5.4, "crosses: the digits", pos="right", color=WAY)
    words(c, 9.7, 4.85, "bars: expected", pos="right", color=MANY)
