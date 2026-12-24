"""P6, Chapter 1, fig:thr-each-way-is-equal. Six rows of ten squares. Each row has the same chance; the number beside it counts the rows with as many dots."""

from _p6_01 import FULL, MANY, WAY, comb, page, square, words

from chb.figlib import figure

ROWS = ("1111111111", "0110101101", "1010101010", "0010110001", "0001010010", "1101000110")


@figure("p6-01-each-way-is-equal", size=(FULL, 2.55), kind="drawing",
        alt="Six rows of ten squares. The first row shows ten dots, and one way does so. The other rows show 6, 5, "
            "4, 3 and 5 dots, and 210, 252, 210, 120 and 252 ways show as many dots.")
def f(c):
    page(c, FULL, 2.55)
    words(c, 2.7, 6.0, "the row")
    words(c, 7.3, 6.0, "its chance")
    words(c, 11.4, 6.0, "ways with as many dots")
    for i, row in enumerate(ROWS):
        y = 4.95 - 0.88 * i
        assert len(row) == 10
        for k, m in enumerate(row):
            square(c, 0.2 + 0.52 * k, y, m == "1", a=0.42)
        c.text((7.3, y + 0.21), "1 in 1024", pos="center", color=WAY)
        c.text((11.4, y + 0.21), f"{comb(10, row.count('1'))}", pos="center", color=MANY)
    assert [comb(10, r.count("1")) for r in ROWS] == [1, 210, 252, 210, 120, 252]
