"""T1, Chapter 8, Section 5. Water from 1 to 80 bar, or air from 1 to 1.1 bar. The answer is in the solutions."""

from _t1 import MASS, WATER, arrow, page, words
from _t1_08 import GREY, panel, pump

from chb.figlib import FULL, figure

H = 2.0


@figure("t1-08-check-two-pumps", size=(FULL, H), kind="drawing",
        alt="Two machines, each with a stream through it and a cable that ends in a question mark. Left 1 kilogram of water in each second from 1 to 80 bar. Right 1 kilogram of air in each second from 1 to 1.1 bar.")
def way(c):
    page(c, FULL, H)
    for k, (name, a, b, colour) in enumerate((("water, 1 kg/s", "1 bar", "80 bar", WATER), ("air, 1 kg/s", "1 bar", "1.1 bar", GREY))):
        x = 3.4 + 6.65 * k
        panel(c, x - 3.25, 0.15, x + 3.25, 4.9, name)
        y = 1.6
        arrow(c, [(x - 2.1, y), (x - 0.55, y)], colour=colour, width=1.7)
        arrow(c, [(x + 0.55, y), (x + 2.1, y)], colour=colour, width=1.7)
        pump(c, x, y, 0.55, MASS)
        words(c, x - 2.2, y - 0.55, a, pos="right")
        words(c, x + 1.35, y - 0.55, b)
        c.path([(x, y + 0.55), (x, 3.35)], width=1.6)
        c.circle((x, 3.65), 0.3, width=1.0, fill="white")
        words(c, x, 3.65, "?")
        words(c, x + 0.45, 3.0, "cable", pos="right", colour="mutedtext")
