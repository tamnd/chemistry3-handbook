"""E1, Chapter 7, fig:bak-yeast-near. A photograph of yeast cells in a light microscope, by Masur, 2010."""

from _e1_07 import page, pointer

from chb.figlib import WIDE, figure, photo

H = 2.5


@figure("e1-07-yeast-near", size=(WIDE, H), kind="photograph",
        alt="Photograph through a light microscope, in grey. Four oval cells lie on a flat ground. On one of them sits a smaller round cell that is still joined to it.")
def yeast_near(c):
    page(c, WIDE, H)
    q = photo.show(c, photo.read("photos/yeast-cells-dic"), 6.3, at=(0.2, 6.1))
    pointer(c, q.p((490, 200)), (6.9, 4.7), "one cell, usually")
    c.text((6.9, 4.2), "5 to 10 µm wide", pos="right", gap=2)
    pointer(c, q.p((660, 520)), (6.9, 2.9), "a young cell")
    pointer(c, q.p((800, 690)), (6.9, 1.5), "the old cell")
