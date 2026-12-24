"""T1, Chapter 10, opening. Two gauges, and the empty place between them: nobody shows the difference."""

from _t1_10 import FULL, GREY, IN, OUT, arrow, dial, figure, page, rect, words

H = 2.0


@figure("t1-10-opening-missing-number", size=(FULL, H), kind="drawing",
        alt="Two round gauges in a row with an empty dashed frame between them. The left gauge is called what goes in and shows 132 cubic metres an hour. The right gauge is called what goes out and shows 27, although the valve there is closed. In the empty frame stands a question mark.")
def way(c):
    page(c, FULL, H)
    for x, name, value, share, colour in ((2.3, "what goes in", "132 m³/h", 0.66, IN), (11.16, "what goes out", "27 m³/h", 0.135, OUT)):
        dial(c, x, 2.65, share, 1.25, colour)
        words(c, x, 4.4, name, colour=colour)
        words(c, x, 0.8, value, colour=colour)
    rect(c, 5.1, 1.4, 8.36, 3.9, colour=GREY, width=1.4, dash="dashed", fill="white")
    words(c, 6.73, 2.65, "?", size="Large", colour=GREY)
    arrow(c, [(3.85, 2.65), (4.95, 2.65)], "mass", IN)
    arrow(c, [(8.5, 2.65), (9.55, 2.65)], "gone", OUT)
