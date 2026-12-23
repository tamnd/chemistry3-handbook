"""S14, Chapter 3, fig:brg-count-the-box. The cell of rock salt four times, each time with one kind of place lit."""

from _s14_03 import STRUT, View, cell, page

from chb.figlib import FULL, figure


@figure("s14-03-count-the-box", size=(FULL, 3.55), kind="crystal",
        alt="Four pictures of the same box with 27 balls. In the first the 8 large blue balls on the corners have their full colour, in the second the 6 large blue balls in the middle of the faces, in the third the 12 small red balls in the middle of the edges, in the fourth the one small red ball in the centre.")
def count_the_box(c):
    page(c, FULL, 3.55)
    for k, (place, words) in enumerate((("corners", "8 corners"), ("faces", "6 faces"), ("edges", "12 edges"), ("centre", "1 centre"))):
        x, y = 3.4 + 6.7 * (k % 2), 6.85 - 4.5 * (k // 2)
        cell(c, View(x, y, 1.22, az=24, el=16), lit=(place,), r=(0.15, 0.22))
        c.text((x + 1.95, y - 1.55), STRUT + words, pos="right", gap=0)
