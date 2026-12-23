"""S2, Chapter 6, fig:dew-find-the-cold-thing. Three pictures, each with one cold thing."""

from _s2 import Art, apple, box, cards, page, spline, thing
from _s2_06 import winter_window
from _s2_can import can
from _s2_fridge import SHELF, fridge

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-find-the-cold-thing", size=(FULL, 2.3), kind="drawing",
        alt=("Three cards. A: a window with snow outside, and a picture that hangs on the wall. B: a can in an open refrigerator, and a cup "
             "on a table. C: a bowl of ice cream, and an apple."))
def find_the_cold_thing(c):
    page(c, FULL, 2.3)
    one, two, three = cards(c, 2.3, "ABC", per=3)
    one, two, three = (Art(c, q.at) for q in (one, two, three))
    winter_window(one.sub((-1.5, 1.0), 0.75), 2.4, 3.0, wet=False)
    one.shape(box(0.75, 1.7, 1.75, 2.9, 0.04), "#FFFFFF", "#7A4B22", 1.6)
    one.shape([(0.85, 1.8), (1.65, 1.8), (1.65, 2.15), (1.3, 2.35), (1.1, 2.1), (0.85, 2.25)], "#8CC27A", None)
    one.dot((1.4, 2.6), 0.12, "#FFD447", "#E8A317", 1.0)
    f = two.sub((-0.05, 0.0), 0.68)
    fridge(f, cold="open")
    can(f.sub((0.2, SHELF["low"] + 0.02), 0.38))
    thing(two.sub((1.5, 0.0), 0.42), "table", "wood")
    thing(two.sub((1.45, 0.67), 0.42), "cup", "pottery")
    q = three.sub((-0.85, 0.95), 0.95)
    for x, y, col, line in ((-0.42, 1.15, "#F7C6CF", "#B5566A"), (0.42, 1.15, "#FBF0D0", "#A68B45"), (0.0, 1.6, "#A9744F", "#5E3A1B")):
        q.dot((x, y), 0.5, col, line, 1.2)
    q.shape(spline([(-1.05, 1.1), (-0.8, 0.45), (-0.35, 0.12), (0.35, 0.12), (0.8, 0.45), (1.05, 1.1), (0, 0.95)]), "#8FB8E0", "#2F5F92", 1.4)
    q.shape(box(-0.4, 0.0, 0.4, 0.15, 0.05), "#8FB8E0", "#2F5F92", 1.2)
    apple(three.sub((1.15, 0.95), 0.85))
