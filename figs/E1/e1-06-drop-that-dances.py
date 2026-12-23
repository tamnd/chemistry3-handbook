"""E1, Chapter 6, fig:pan-dance. A drop of water that rides on its own steam, and a drawing of the gap."""

import math

from _e1 import WATER, page
from _e1_06 import FILL, HOT, STEEL, quad, tint

from chb.figlib import FULL, figure, photo


@figure("e1-06-drop-that-dances", size=(FULL, 2.45), kind="photograph",
        alt="Left a photograph: a round flat drop of water on a hot metal plate, with lamps mirrored in it. Right a drawing of a drop from the side. It "
            "does not touch the hot metal. In the gap below it arrows show the steam that flows out to both sides.")
def dances(c):
    page(c, FULL, 2.45)
    photo.show(c, photo.read("photos/leidenfrost-drop"), 6.7, (0, 6.1), credit=False)
    c.text((0, 0.72), "Photograph: Cryonic07,", pos="right", gap=0)
    c.text((0, 0.3), "CC BY-SA 3.0, made smaller", pos="right", gap=0)
    y = 1.9
    quad(c, 7.5, y - 0.55, 13.2, y, color=STEEL, width=0.8, fill=tint(HOT, 0.6), layer=FILL)
    edge = []
    for k in range(90):
        u, v = math.cos(math.radians(4 * k)), math.sin(math.radians(4 * k))
        up = math.copysign(abs(v) ** 0.75, v)
        edge.append((10.35 + 1.95 * math.copysign(abs(u) ** 0.8, u), y + 1.05 + 0.72 * up + (0.1 * (1 - u * u) if v < 0 else 0)))
    c.path(edge, closed=True, color=WATER, width=1.1, fill=tint(WATER, 0.75), layer=FILL)
    c.text((10.35, y + 1.1), "water", pos="center")
    c.text((10.35, y - 0.28), "hot metal", pos="center")
    for s in (-1, 1):
        for a, b in ((0.25, 1.05), (1.35, 2.5)):
            c.arrow((10.35 + s * a, y + 0.17), (10.35 + s * b, y + 0.17), color=HOT, width=1.4)
    c.text((10.35, y + 2.45), "steam flows out below it", pos="center")
    c.text((10.35, 0.72), "not to scale", pos="center")
