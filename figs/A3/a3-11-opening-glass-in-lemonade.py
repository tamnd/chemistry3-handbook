"""A3, Chapter 11: opening glass in lemonade."""

import math

from _a3_11 import GREY, INK, cup, lines, page, screen, stick, words
from chb.figlib import FULL, figure


@figure("a3-11-opening-glass-in-lemonade", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A cup of yellow lemonade with a slice of lemon on its rim. A stick with a round bulb of thin glass stands in it. A "
            "wire goes from the stick to a small box that shows 3.10. A question asks how the wall can know what is outside.")
def opening_glass_in_lemonade(c):
    page(c, FULL, 2.7)
    cup(c, 1.6, 6.6, 0.6, 4.4, 0.8, "#FEF3C7")
    x, y = 6.45, 4.45
    c.circle((x, y), 0.85, fill="#FDE68A", color="#A16207", width=1.6, layer=1)
    for k in range(8):
        a = math.pi * k / 4
        c.segment((x, y), (x + 0.68 * math.cos(a), y + 0.68 * math.sin(a)), color="#A16207", width=0.9, layer=1)
    stick(c, 3.9, 1.75, 5.9, 0.95)
    c.path([(3.9, 5.9), (3.9, 6.35), (10.4, 6.35), (10.4, 5.2)], color=INK, width=1.3)
    screen(c, 10.4, 4.4, "3.10", 2.8, 1.5)
    words(c, 10.4, 3.25, "a number that stands still")
    c.segment((4.55, 1.75), (7.5, 1.75), color=GREY, width=0.8)
    lines(c, 7.65, 1.95, ["a closed wall of thin glass:", "how does it know what is outside?"], pos="right")
