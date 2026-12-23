"""S1, Chapter 6, fig:flo-drop-it-in. All eight things in one tub. Six float and two sink."""

from _s1 import CM, page
from _s1_06 import floats, lie, tub

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-drop-it-in", size=(FULL, 2.9), kind="drawing",
        alt="A very wide clear tub with water. At the top of the water lie a huge pumpkin, a wooden board, a plastic bottle, an apple, a ball and a metal bowl. On the bottom lie a stone and a metal spoon.")
def drop_it_in(c):
    page(c, FULL, 2.9)
    x = CM * FULL / 2
    with tub(c, x, 0.3, 6.45, 6.0, 0.7) as (top, low):
        floats(c, "pumpkin", 2.35, top, 1.02)
        floats(c, "board", 4.95, top, 0.72)
        floats(c, "bottle", 7.05, top, 0.62)
        floats(c, "apple", 8.75, top, 0.62)
        floats(c, "ball", 10.05, top, 0.72)
        floats(c, "bowl", 11.65, top, 0.78)
        lie(c, "stone", (4.3, low + 0.05), 1.0)
        lie(c, "metal spoon", (8.7, low + 0.05), 0.55)
