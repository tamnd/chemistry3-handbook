"""E3, Chapter 11, fig:hur-hurdles. The hurdles of a salami in the order of time."""

from _e3_11 import ACID, COLD, FULL, GREY, GUARD, INK, SMOKE, SUGAR, figure, hurdle, lines, page, rod, words

ROW = (("good bacteria", "take the place", 1.5, GUARD), ("their acid", "lowers the pH", 1.75, ACID), ("salt and drying", "take the water", 2.1, SUGAR), ("smoke", "at the skin", 1.0, SMOKE), ("a cool room", "slows all", 1.25, COLD))


@figure("e3-11-hurdles", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A cell runs along a track from left to right toward five low hurdles: good bacteria that take the place, their acid, salt and "
            "drying, smoke at the skin, and a cool room. An arrow under the track says days on the left and weeks on the right.")
def hurdles(c):
    page(c, FULL, 2.45)
    c.segment((0.2, 2.1), (13.25, 2.1), color=INK, width=1.8)
    rod(c, 0.7, 3.6, 0.6, 0.15, 25)
    c.path([(1.0, 3.8), (1.35, 4.05), (1.75, 4.1)], color=GUARD, width=1.4, arrow="->")
    for k, (a, b, h, color) in enumerate(ROW):
        x = 2.45 + 2.45 * k
        hurdle(c, x, 2.1, h, 1.1, color)
        lines(c, x, 1.4, [a, b])
        words(c, x, 2.1 + h + 0.4, str(k + 1), color=color)
    c.arrow((2.1, 0.45), (12.0, 0.45), color=GREY)
    words(c, 0.3, 0.45, "first days", pos="right", color="mutedtext")
    words(c, 13.25, 0.45, "weeks", pos="left", color="mutedtext")
