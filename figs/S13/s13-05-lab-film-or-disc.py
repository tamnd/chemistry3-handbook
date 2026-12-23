"""S13, Chapter 5, fig:fla-lab-film-or-disc. The way of the light through a film, and from a whole disc that is held flat."""

import math

from _s13 import page

from chb.figlib import FULL, figure

COLOURS = "real"
FAN = (("#7C3AED", 13), ("#2563EB", 15), ("#15803D", 17.5), ("#EAB308", 20), ("#DC2626", 23))


def eye(c, x, y, s=0.32):
    """An eye from the side that looks to the left."""
    c.circle((x, y), s, color="ink", fill="white", width=0.9)
    c.circle((x - 0.6 * s, y), 0.38 * s, color="ink", fill="ink", width=0.4)


@figure("s13-05-lab-film-or-disc", size=(FULL, 2.3), kind="drawing",
        alt="Left: light from a slit goes through a film. One part goes straight on, and beside it the light spreads into violet, blue, green, yellow and red. Right: a whole disc is held flat like a plate below the eye. "
            "Light from a lamp with a cover, two metres away, comes from it to the eye in colours.")
def ways(c):
    page(c, FULL, 2.3)
    y = 4.1
    c.segment((0.5, y - 1.1), (0.5, y - 0.1), color="ink", width=3)
    c.segment((0.5, y + 0.1), (0.5, y + 1.1), color="ink", width=3)
    c.arrow((0.55, y), (2.9, y), color="ink", width=1.2)
    c.segment((2.95, y - 0.9), (2.95, y + 0.9), color="#0F6868", width=3)
    c.arrow((3.0, y), (5.7, y), color="muted", width=1.0)
    for ink, a in FAN:
        r = math.radians(-a * 1.5)
        c.arrow((3.0, y), (3.0 + 2.7 * math.cos(r), y + 2.7 * math.sin(r)), color=ink, width=1.5)
    c.text((0.5, y - 1.45), "slit", gap=0, size="small")
    c.text((2.95, y + 1.2), "film", gap=0, size="small")
    c.text((4.7, y + 0.3), "straight on", gap=0, size="small")
    c.text((2.9, 0.45), "through a film", gap=0)
    # the disc, seen from the side
    x0, y0 = 9.6, 1.75
    c.path([(x0 - 1.5, y0 - 0.06), (x0 + 1.5, y0 - 0.06), (x0 + 1.5, y0 + 0.06), (x0 - 1.5, y0 + 0.06)], closed=True, color="ink", width=0.9, fill="light")
    c.circle((7.35, 4.7), 0.3, color="ink", fill="#FDE68A", width=0.9)
    c.arrow((7.58, 4.42), (x0 - 0.05, y0 + 0.13), color="ink", width=1.2)
    e = (12.0, 4.6)
    for j, (ink, _) in enumerate(FAN):
        c.segment((x0 + 0.02 + 0.1 * j, y0 + 0.1), (e[0] - 0.36 + 0.05 * j, e[1] - 0.28 - 0.04 * j), color=ink, width=1.5)
    eye(c, *e)
    c.text((7.35, 5.25), "lamp, 2 m away", gap=0, size="small", pos="center")
    c.text((x0 - 1.7, y0), "disc, whole", pos="left", gap=0, size="small")
    c.text((x0 + 0.6, 0.45), "from a whole disc", gap=0)
