"""S13, Chapter 1, fig:ray-guess-a. The plus is spread evenly through the ball, and the electrons sit in it."""

import math

from _s13_01 import PROTON, electron, figure, page, tint


@figure("s13-01-guess-a-spread-plus", size=(3.2, 1.75), kind="particles",
        alt="A ball with an even red ground that is named plus everywhere. Six electrons sit inside it, one near the middle and five "
            "around it.")
def spread(c):
    page(c, 3.2, 1.75)
    x, y, r = 2.35, 2.2, 1.85
    c.circle((x, y), r, color=PROTON, width=1.0, fill=tint(PROTON, 0.7))
    electron(c, x, y, 0.2)
    for i in range(5):
        a = math.radians(90 + 72 * i)
        electron(c, x + 1.1 * math.cos(a), y + 1.1 * math.sin(a), 0.2)
    c.segment((x + 1.5, y + 0.55), (4.75, 3.2), color="muted", width=0.7)
    c.text((4.85, 3.2), "plus, evenly", pos="right", gap=0, color=PROTON)
    c.text((4.85, 2.78), "spread: +6", pos="right", gap=0, color=PROTON)
    c.segment((x + 1.25, y - 0.89), (4.75, 1.3), color="muted", width=0.7)
    c.text((4.85, 1.3), "electrons: −6", pos="right", gap=0)
