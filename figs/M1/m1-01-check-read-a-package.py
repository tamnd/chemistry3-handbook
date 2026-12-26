"""M1, Chapter 1, fig:btl-check-read-a-package. The bottom of a tray with its sign."""

from _m1_01 import page, tint, triangle, words

from chb.figlib import FULL, figure

W = FULL * 0.8


@figure("m1-01-check-read-a-package", size=(W, 1.6), kind="drawing",
        alt="The bottom of a tray with round corners and a rim. In its middle stands a triangle with the number 5 and the letters PP.")
def tray(c):
    page(c, W, 1.6)
    c.rounded_rect(1.4, 0.2, 9.4, 3.9, 0.55, fill=tint("#8FA3B5", 0.72), color="ink", width=1.4)
    c.rounded_rect(1.9, 0.6, 8.9, 3.5, 0.4, fill=tint("#8FA3B5", 0.85), color="muted", width=0.9)
    for x in (2.5, 3.0, 3.5, 7.3, 7.8, 8.3):
        c.segment((x, 1.0), (x, 3.1), color="muted", width=0.8)
    triangle(c, 5.4, 2.2, 0.8, "5", width=1.8)
    words(c, 5.4, 1.25, "PP")
