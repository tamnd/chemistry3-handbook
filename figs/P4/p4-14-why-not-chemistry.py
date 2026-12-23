"""P4, Chapter 14, fig:osc-why-not. Three things that are wrong with the equations of Lotka as chemistry."""

import math

from _p4_14 import BACK, FORWARD, FULL, GREY, HIDDEN, USED, card, lines, page

from chb.figlib import figure

CIRCLE = [(math.cos(k * math.pi / 40), math.sin(k * math.pi / 40)) for k in range(80)]


@figure("p4-14-why-not-chemistry", size=(FULL, 2.2), kind="drawing",
        alt="Three cards. No way back: an arrow to the right, and a crossed out arrow to the left. Food without end: a line for the fuel A that stays "
            "level for ever. It forgets nothing: three loops inside each other, one for each start.")
def cards(c):
    page(c, FULL, 2.2)
    for i, (name, one, two) in enumerate((("no way back", "a real step", "has a reverse"), ("food without end", "a real vessel", "runs out of A"),
                                          ("it forgets nothing", "real swings of one", "mixture are alike"))):
        x = 0.1 + 4.5 * i
        card(c, x, 0.15, x + 4.25, 5.4, "muted")
        c.text((x + 2.12, 5.0), name, pos="center", color=BACK)
        lines(c, x + 2.12, 1.1, one, two, pos="center", step=0.45)
    c.path([(1.0, 3.6), (3.45, 3.6)], color=FORWARD, width=1.8, arrow="->")
    c.path([(3.45, 2.6), (1.0, 2.6)], color=GREY, width=1.2, arrow="->", dash="dashed")
    c.segment((2.0, 2.3), (2.5, 2.9), color=BACK, width=1.6)
    c.segment((2.0, 2.9), (2.5, 2.3), color=BACK, width=1.6)
    c.path([(5.5, 4.4), (5.5, 2.1), (8.2, 2.1)], width=0.9)
    c.segment((5.5, 3.7), (8.1, 3.7), color=USED, width=1.8)
    c.label((5.25, 3.7), "\\mathrm{A}", pos="center", color=USED)
    c.label((8.35, 1.9), "t", pos="center")
    for a, b in ((0.35, 0.3), (0.8, 0.65), (1.35, 1.1)):
        c.path([(11.2 + a * u, 3.15 + b * v) for u, v in CIRCLE], closed=True, color=HIDDEN, width=1.2)
    c.point((11.2, 3.15), r=1.8)
