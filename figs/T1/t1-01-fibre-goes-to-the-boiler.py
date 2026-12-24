"""T1, Chapter 1. The part of the mill in which the fibre becomes heat."""

from _t1 import ENERGY, arrow, page, words
from _t1_flowsheet import Sheet
from _t1_mill import MILL

from chb.figlib import FULL, figure

H = 2.5
assert MILL.total(5) == 29 and MILL.total(9) == 65


@figure("t1-01-fibre-goes-to-the-boiler", size=(FULL, H), kind="drawing",
        alt="Four boxes. In the lower row press, clean and boil down. Pressed fibre, stream 5, goes up from press into the box burn, which stands above. Smoke and ash leave it. From burn a red wavy arrow with the word heat goes to boil down. Steam leaves boil down.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    y = 1.5
    s.unit("press", 2.7, y, "press")
    s.unit("clean", 6.4, y, "clean")
    s.unit("boil", 10.1, y, "boil down")
    s.unit("burn", 6.4, 4.4, "burn", colour=ENERGY)
    s.go(3, (0.2, y), "press", "cane", where=(0.15, y + 0.55, "right"))
    s.go(6, "press", "clean", "juice", where=(4.55, y + 0.55, "center"))
    s.go(8, "clean", "boil", "clear juice", where=(8.15, y - 0.6, "center"))
    s.go(5, "press", "burn", out="top", via=[(2.7, 4.4)], at=0.72, width=1.8, text=["pressed", "fibre"], where=(2.45, 3.3, "left"))
    s.go(9, "boil", (10.7, 4.9), "steam", out="top", leave=0.6, kind="gone", at=0.7, where=(11.05, 4.75, "right"))
    s.go(10, "boil", (13.2, y), "syrup", where=(13.3, y + 0.55, "left"))
    arrow(c, [(7.35, 4.4), (9.5, 4.4), (9.5, 1.925)], "energy", width=1.8)
    words(c, 8.45, 4.7, "heat", colour=ENERGY)
    arrow(c, [(6.4, 4.825), (6.4, 5.75)], "gone")
    words(c, 6.7, 5.6, "smoke, ash", pos="right")
