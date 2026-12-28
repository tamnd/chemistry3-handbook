"""T2, Chapter 7, fig:hxr-look-here-first. One wall and two streams in opposite directions, with four pairs of temperatures."""

from _t2_07 import BACK, COLD, FULL, HEAT, arrow, deg, figure, flux, hatch, page, rect, words


@figure("t2-07-look-here-first", size=(FULL, 2.3), kind="drawing",
        alt="A long wall. Above it the hot stream runs to the right and cools from 60 over 50 and 40 to 30 degrees. Below it the cold stream runs to the left and warms from 20 over "
            "30 and 40 to 50 degrees. At each place the hot stream is 10 degrees hotter, and heat goes down through the wall.")
def views(c):
    page(c, FULL, 2.3)
    rect(c, 1.7, 3.3, 11.9, 4.5, colour=None, fill=HEAT, k=0.86, width=0, layer=BACK)
    rect(c, 1.7, 1.7, 11.9, 2.9, colour=None, fill=COLD, k=0.86, width=0, layer=BACK)
    hatch(c, 1.7, 2.9, 11.9, 3.3)
    for i in range(4):
        x = 2.4 + 2.93 * i
        words(c, x, 4.15, deg(60 - 10 * i), colour=HEAT)
        words(c, x, 2.05, deg(50 - 10 * i), colour=COLD)
        flux(c, (x, 3.85), (x, 2.4), "heat")
        if i < 3:
            arrow(c, (x + 0.8, 4.15), (x + 2.1, 4.15), HEAT, 1.8)
            arrow(c, (x + 2.1, 2.05), (x + 0.8, 2.05), COLD, 1.8)
    words(c, 1.5, 3.95, ["hot", "in"], pos="left", colour=HEAT)
    words(c, 12.1, 2.25, ["cold", "in"], pos="right", colour=COLD)
    words(c, 6.8, 5.2, "the hot stream runs to the right and cools")
    words(c, 6.8, 1.1, "the cold stream runs to the left and gets warm")
    words(c, 6.8, 0.35, "at each place the step is 10 K", colour="mutedtext")
