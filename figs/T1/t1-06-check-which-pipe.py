"""T1, Chapter 6, Section 1, for the check. Three pipes of one width, with gases in three kinds of weather."""

from _t1 import arrow, page
from _t1_06 import GREY, rect, tint, words

from chb.figlib import FULL, figure

H = 2.3
PIPES = (("A", "1 bar, 20 °C"), ("B", "1 bar, 300 °C"), ("C", "4 bar, 20 °C"))


@figure("t1-06-check-which-pipe", size=(FULL, H), kind="drawing",
        alt="Three pipes of the same width, A, B and C. In A the gas has 1 bar and 20 degrees Celsius, in B 1 bar and 300 degrees, in C 4 bar and 20 degrees. The arrows of the speed have the same length in all three.")
def way(c):
    page(c, FULL, H)
    for k, (name, state) in enumerate(PIPES):
        y = 4.55 - 1.5 * k
        rect(c, 1.3, y - 0.42, 11.8, y + 0.42, colour=None, fill=tint(GREY, 0.9))
        for d in (-0.42, 0.42):
            c.segment((1.3, y + d), (11.8, y + d), width=1.3)
        words(c, 0.8, y, name)
        words(c, 4.6, y, state)
        arrow(c, [(8.3, y), (10.6, y)], width=1.5)
    words(c, 9.45, 5.4, "the same speed", colour="mutedtext")
