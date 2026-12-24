"""F5, Chapter 10: 400 points in a square, and the share of them in a quarter circle."""

import math

from _f5_10 import CHOSEN, LOST, STRUT, Dice, page, says

from chb.figlib import FULL, figure


@figure("f5-10-points-in-a-circle", size=(FULL, 2.9), kind="drawing",
        alt="A square with a quarter circle in it and 400 points without order. The 315 points inside the quarter circle are filled, the 85 outside are "
            "open rings. Beside it the count: 315 of 400 is 0.7875, and four times this is 3.15.")
def circle(c):
    page(c, FULL, 2.9)
    x0, y0, s = 0.6, 0.45, 6.4
    c.polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], color="ink", width=1.0, fill="white")
    arc = [(x0 + s * math.cos(w * math.pi / 180), y0 + s * math.sin(w * math.pi / 180)) for w in range(0, 91, 2)]
    c.polygon([(x0, y0), *arc], color="#C7D2FE", width=0.3, fill="#EEF2FF")
    c.path(arc, color=CHOSEN, width=1.6)
    dice, inside = Dice(10), 0
    for _ in range(400):
        a, b = dice.next(), dice.next()
        p = (x0 + s * a, y0 + s * b)
        if a * a + b * b < 1:
            inside += 1
            c.circle(p, 0.055, n=12, color=CHOSEN, width=0.4, fill=CHOSEN)
        else:
            c.circle(p, 0.065, n=12, color=LOST, width=0.8, fill="white")
    assert inside == 315
    c.text((x0, 0.18), "0")
    c.text((x0 + s, 0.18), "1")
    says(c, 7.7, 5.7, "filled, inside: 315", color=CHOSEN, size="")
    says(c, 7.7, 5.05, "open, outside: 85", color=LOST, size="")
    c.label((7.7, 3.7), r"\frac{315}{400} = 0.7875", pos="right", gap=0)
    c.label((7.7, 2.5), r"4 \times 0.7875 = 3.150", pos="right", gap=0)
    c.text((7.7, 1.6), STRUT + "and $\\pi$ is 3.142", pos="right", gap=0, color="muted")
