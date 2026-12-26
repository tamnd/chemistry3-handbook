"""T1, Chapter 8, Section 1. One box and its two books: kilograms and kilojoules."""

from _t1 import ENERGY, MASS, arrow, page, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure
from chb.figlib.table import Table

H = 3.0
MW = {1: (300, 25.1), 2: (100, 33.5), 3: (400, 100.4)}               # kg and MJ: 20, 80 and 60 degrees Celsius, zero at 0 degrees
HEAT = 41.8
for _n, _t in ((1, 20), (2, 80), (3, 60)):
    assert abs(MW[_n][0] * 4.184 * _t / 1000 - MW[_n][1]) < 0.06
assert MW[1][0] + MW[2][0] == MW[3][0] and abs(MW[1][1] + MW[2][1] + HEAT - MW[3][1]) < 0.05


@figure("t1-08-two-books", size=(FULL, H), kind="drawing",
        alt="At the top a box with two streams in, one stream out and heat through the wall. Below it two tables. The left one has kilograms: 300 and 100 in, 400 out. The right one has megajoules: 25.1 and 33.5 with the streams and 41.8 as heat in, 100.4 out. Only the right one has a row for heat.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    x, y = 6.73, 6.1
    s.unit("box", x, y, "mix and warm", w=2.8, h=1.1, colour=MASS)
    s.go(1, (3.0, y + 0.3), "box", "cold water", enter=0.3, at=0.35)
    s.go(2, (3.0, y - 0.3), "box", "hot water", enter=-0.3, at=0.6)
    s.go(3, "box", (10.4, y), "warm water")
    s.around("box", pad=0.35)
    arrow(c, [(x, 4.45), (x, y - 0.55)], "energy")
    words(c, x + 0.2, 4.6, "heat", pos="right", colour=ENERGY)
    for x0, name, k, colour in ((0.55, "Book of kilograms", 0, MASS), (7.35, "Book of megajoules", 1, ENERGY)):
        words(c, x0 + 2.75, 3.85, name, colour=colour)
        f = (lambda v: f"{v:g}") if k == 0 else (lambda v: f"{v:.1f}")
        rows = [[f(MW[1][k]), ""], [f(MW[2][k]), ""], [f(HEAT) if k else "", ""], ["", f(MW[3][k])],
                [f(MW[1][k] + MW[2][k] + (HEAT if k else 0)), f(MW[3][k])]]
        t = Table(c, rows, head=["in", "out"], left=["stream 1", "stream 2", "heat", "stream 3", "sum"], at=(x0 + 1.75, 3.5), height=0.5, widths=[1.6, 1.6])
        c.segment((t.x[0], t.bottom + 0.5), (t.x[-1], t.bottom + 0.5), color="muted", width=0.5)

