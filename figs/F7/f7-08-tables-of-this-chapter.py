"""F7, Chapter 8, fig:wig-tables. The tables of C2v, C3v, Td and D3h with x, y, z and the turns."""

from _f7 import page
from _f7_08 import small_table

from chb.figlib import FULL, figure


@figure("f7-08-tables-of-this-chapter", size=(FULL, 3.0), kind="drawing",
        alt="Four tables of characters, printed from the groups. In C2v the row A1 has z, A2 has R z, B1 has x and R y, and B2 has y and R x. In C3v the row A1 has z, A2 has R z, and E has the pairs x, y and R x, R y. In Td the row T1 has the three turns and T2 has x, y, z. In D3h the row A2 with one line has R z, E with one line has x and y, A2 with two lines has z, and E with two lines has R x and R y.")
def tables(c):
    page(c, FULL, 3.0)
    small_table(c, 0.25, 7.35, "C2v", w=0.87, h=0.47)
    small_table(c, 0.25, 3.8, "D3h", w=0.62, h=0.47)
    small_table(c, 7.0, 7.35, "C3v", w=0.95, h=0.47, last=2.15)
    small_table(c, 7.0, 3.8, "Td", w=0.7, h=0.47)
