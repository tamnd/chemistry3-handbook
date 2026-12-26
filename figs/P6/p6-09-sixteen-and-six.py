"""P6, Chapter 9, fig:lef-sixteen. The 16 settings of four lines round one oxygen atom."""

import itertools

from _p6_09 import FULL, GREY, MANY, SMALL, STORE, page, rect, water_sheet, words
from chb.figlib import figure

COLOURS = "real"
FAR = {"R": (0, 1, "L"), "L": (0, -1, "R"), "U": (-1, 0, "D"), "D": (1, 0, "U")}
BY = {n: [set(m) for m in itertools.combinations("ULRD", n)] for n in range(5)}
assert [len(BY[n]) for n in range(5)] == [1, 4, 6, 4, 1]


@figure("p6-09-sixteen-and-six", size=(FULL, 2.75), kind="drawing",
        alt="Sixteen small pictures of an oxygen atom with four lines. Top row: one with no near hydrogen atom, four with one. Middle "
            "row, in frames: six with two near hydrogen atoms. Bottom row: four with three near, one with four near.")
def f(c):
    page(c, FULL, 2.75)

    def one(x, y, near):
        water_sheet(c, x, y, {(0, 0, m) if m in near else FAR[m] for m in "RLUD"}, 1, 1, 0.98, big=0.18, small=0.11, reach=0.8)
    rows = ((5.7, ((0, 0), (1, 0), (1, 1), (1, 2), (1, 3))), (3.45, tuple((2, i) for i in range(6))), (1.2, ((3, 0), (3, 1), (3, 2), (3, 3), (4, 0))))
    for y, cells in rows:
        for i, (n, k) in enumerate(cells):
            x = 1.35 + 2.15 * i
            if n == 2:
                rect(c, x - 0.96, y - 0.98, x + 0.96, y + 0.98, color=MANY, fill=MANY, k=0.88, width=1.4)
            one(x, y, BY[n][k])
    for x, y, a in ((12.1, 5.95, "0 near: 1"), (12.1, 5.4, "1 near: 4"), (12.1, 1.45, "3 near: 4"), (12.1, 0.9, "4 near: 1")):
        words(c, x, y, a, color=STORE)
    words(c, 12.1, 4.72, "2 near: 6, good", color=MANY, size=SMALL)
    c.segment((2.42, 4.85), (2.42, 6.6), color=GREY, width=0.5)
    c.segment((8.87, 0.3), (8.87, 2.1), color=GREY, width=0.5)
