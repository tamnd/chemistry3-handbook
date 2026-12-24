"""T1, Chapter 1, a check question. Three small plants, each with one fault in its sheet."""

from _t1 import page, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 3.2


@figure("t1-01-check-find-the-fault", size=(FULL, H), kind="drawing",
        alt="Three flow sheets. A: apples go into the box press, and juice comes out into the box warm, which gives warm juice. B: milk goes into the box skim, cream and thin milk come out, and two arrows have the number 2. C: slices of bread go into a box with the words hall 3, toast and steam come out.")
def way(c):
    page(c, FULL, H)
    a = Sheet(c)
    y = 6.7
    words(c, 0.1, y + 0.75, "A", pos="right")
    a.unit("press", 4.2, y, "press", w=1.7)
    a.unit("warm", 8.0, y, "warm", w=1.7)
    a.go(1, (2.1, y), "press", "apples")
    a.go(2, "press", "warm", "juice", where=(6.1, y + 0.55, "center"))
    a.go(3, "warm", (10.5, y), "warm juice")
    b = Sheet(c)
    y = 4.2
    words(c, 0.1, y + 0.75, "B", pos="right")
    b.unit("skim", 4.2, y, "skim", w=1.7)
    b.unit("cool", 8.0, y, "cool", w=1.7)
    b.go(1, (2.1, y), "skim", "milk")
    b.go(2, "skim", (4.2, y + 1.25), "cream", out="top", where=(4.5, y + 1.1, "right"))
    b.go(2, "skim", "cool", "thin milk", where=(6.1, y + 0.55, "center"))
    b.go(3, "cool", (10.5, y), "cold thin milk")
    d = Sheet(c)
    y = 1.3
    words(c, 0.1, y + 0.75, "C", pos="right")
    d.unit("hall", 4.2, y, "hall 3", w=1.7)
    d.unit("pack", 8.0, y, "pack", w=1.7)
    d.go(1, (2.1, y), "hall", "bread")
    d.go(2, "hall", (4.2, y + 1.25), "steam", out="top", kind="gone", where=(4.5, y + 1.1, "right"))
    d.go(3, "hall", "pack", "brown bread", where=(6.1, y + 0.55, "center"))
    d.go(4, "pack", (10.5, y), "parcels")
