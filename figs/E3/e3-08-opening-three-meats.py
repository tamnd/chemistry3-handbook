"""E3, Chapter 8. Four colours of one pigment."""

from _e3_08 import BRIGHT, BROWN, FULL, GREY, PINK, PURPLE, bent, figure, lines, page, slab


@figure("e3-08-opening-three-meats", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Four pieces of meat side by side. A fresh cut is purple, the same cut after half an hour in air is bright red, "
             "after some days in the fridge it is brown, and a slice of cooked ham is pink. Arrows join the first three.")
def opening_three_meats(c):
    page(c, FULL, 2.0)
    for x, color, name in ((1.75, PURPLE, ("a fresh cut",)), (5.05, BRIGHT, ("half an hour", "in air")), (8.35, BROWN, ("some days", "in the fridge")), (11.7, PINK, ("cooked ham",))):
        slab(c, x - 1.25, 1.9, x + 1.25, 3.7, color)
        lines(c, x, 1.05, name)
    for x in (3.4, 6.7):
        bent(c, (x - 0.75, 4.15), (x + 0.75, 4.15), 0.25, GREY)
