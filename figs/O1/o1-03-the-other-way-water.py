"""O1, Chapter 3, fig:whe-water. Water round an ion with a dense charge and round an ion with a spread charge, as an idea."""

import math

from _o1_03 import RICH, page, sign, tint, words

from chb.figlib import FULL, figure
from chb.figlib import elements as el

COLOURS = "real"


def water(c, x, y, angle, r=0.23):
    """A molecule of water that turns one hydrogen to the direction of angle, in degrees."""
    for a in (angle, angle + 104.5):
        t = math.radians(a)
        el.atom(c, (x + 0.3 * math.cos(t), y + 0.3 * math.sin(t)), "H", 0.15, "none")
    el.atom(c, (x, y), "O", r, "none")


@figure("o1-03-the-other-way-water", size=(FULL, 2.3), kind="particles",
        alt="On the left a small dark red ball with a minus and eight molecules of water in a ring. Each turns a hydrogen to the ball. On the right a large pale "
            "red ball with a minus. Four molecules of water turn a hydrogen to it, and six others lie in all directions.")
def other_way(c):
    page(c, FULL, 2.3)
    y0 = 3.3
    c.circle((3.2, y0), 0.55, fill=tint(RICH, 0.35), color=RICH, width=0.9)
    sign(c, 3.2, y0, False, "ink", 0.16, 1.8)
    for k in range(8):
        t = 45 * k + 10
        water(c, 3.2 + 1.32 * math.cos(math.radians(t)), y0 + 1.32 * math.sin(math.radians(t)), t + 180)
    c.circle((9.7, y0), 1.05, fill=tint(RICH, 0.8), color=RICH, width=0.9)
    sign(c, 9.7, y0, False, "ink", 0.16, 1.8)
    for t in (30, 120, 215, 300):
        water(c, 9.7 + 1.75 * math.cos(math.radians(t)), y0 + 1.75 * math.sin(math.radians(t)), t + 180)
    for x, y, a in ((7.1, 4.9, 20), (6.95, 3.1, 250), (12.35, 3.0, 300), (12.4, 4.75, 100), (7.3, 1.45, 70), (11.6, 1.35, 340)):
        water(c, x, y, a)
    words(c, 3.2, 0.7, "dense charge: much order")
    words(c, 9.7, 0.7, "spread charge: less order")
