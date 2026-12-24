"""F5, Chapter 10: a clock that runs down, and the same dice at each moment."""

import math

from _f5_10 import BAD, CHOSEN, FINE, GOOD, STRUT, die, page

from chb.figlib import FULL, figure


@figure("f5-10-error-due", size=(FULL, 2.3), kind="story",
        alt="Left, under the word wrong, a molecule with a clock on which most of the ring is used up and the hand is near the end. Right, the same molecule "
            "at minute 34, 80 and 90, each time with the same die and the same chance of 6.7 percent for the next minute.")
def due(c):
    page(c, FULL, 2.3)
    c.text((2.6, 5.45), STRUT + "wrong: the time runs out", color=BAD)
    x, y, r = 2.6, 3.0, 1.45
    end = math.radians(90 - 330)
    pts = [(x + r * math.cos(math.radians(90 - w)), y + r * math.sin(math.radians(90 - w))) for w in range(0, 331, 5)]
    c.circle((x, y), r, color="ink", width=1.4, fill="white")
    c.polygon([(x, y), *pts], color="#F3D6DC", width=0.3, fill="#F8D9E0")
    c.circle((x, y), r, color="ink", width=1.4)
    for w in range(0, 360, 30):
        a, b = math.cos(math.radians(w)), math.sin(math.radians(w))
        c.segment((x + 0.9 * r * a, y + 0.9 * r * b), (x + r * a, y + r * b), color="ink", width=0.8)
    c.arrow((x, y), (x + 1.2 * math.cos(end), y + 1.2 * math.sin(end)), color=BAD, width=2.0)
    c.circle((x, y), 0.24, color=CHOSEN, width=0.8, fill=CHOSEN)
    c.text((2.6, 0.9), STRUT + "``It must go any moment.''", size=FINE, color=BAD)
    c.segment((5.35, 0.3), (5.35, 5.6), color="light", width=0.9)
    c.text((9.4, 5.45), STRUT + "right: the same dice each time", color=GOOD)
    for i, t in enumerate((34, 80, 90)):
        px = 6.75 + 2.65 * i
        c.circle((px, 4.35), 0.26, color=CHOSEN, width=0.8, fill=CHOSEN)
        die(c, px, 3.05, 1.15)
        c.text((px, 1.95), STRUT + "6.7 percent", size=FINE)
        c.text((px, 0.9), STRUT + f"minute {t}", size=FINE)
        if i < 2:
            c.arrow((px + 0.85, 3.05), (px + 1.8, 3.05), color="muted", width=1.0)
    assert round(100 * (1 - math.exp(-math.log(2) / 10)), 1) == 6.7
