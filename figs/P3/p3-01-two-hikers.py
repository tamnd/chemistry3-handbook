"""P3, Chapter 1, fig:zer-two-hikers. Two paths on one mountain side, and one difference of height."""

from _p3 import STRUT, page, tint
from _p3_01 import ICE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

W, H = FULL, 2.9


def house(c, x, y, s, colour):
    c.polygon([(x - s, y), (x + s, y), (x + s, y + s), (x - s, y + s)], fill="white", color="ink", width=1.0)
    c.polygon([(x - 1.2 * s, y + s), (x + 1.2 * s, y + s), (x, y + 1.9 * s)], fill=tint(colour, 0.4), color="ink", width=1.0)


@figure("p3-01-two-hikers", size=(W, H), kind="drawing",
        alt="A mountain side with a village at the bottom and a hut near the top. A short steep path goes straight up. A long path goes far to the right around a lake and comes back to the hut. "
            "Beside the mountain a double arrow between two level lines says 800 metres, for both.")
def hikers(c):
    page(c, W, H)
    c.path([(0.2, 0.55), (1.6, 0.8), (3.0, 2.3), (4.3, 5.0), (5.5, 6.7), (6.6, 6.2), (7.8, 4.7), (9.4, 3.3), (10.9, 1.5), (11.6, 0.55)], color=None, fill=tint("#6B8E5A", 0.8), smooth=True, closed=False)
    village, hut = (2.6, 1.0), (5.3, 5.3)
    c.path([(village[0] - 0.2, 1.05), (3.2, 1.9), (3.55, 2.6), (4.3, 3.5), (4.45, 4.2), (hut[0] - 0.35, hut[1] + 0.05)], color="series1", width=2.0, smooth=True)
    c.path([(village[0] + 0.5, 1.05), (4.6, 1.0), (7.0, 0.95), (9.3, 1.35), (9.9, 2.1), (9.0, 2.85), (7.8, 3.15), (7.2, 3.9), (6.4, 4.7), (hut[0] + 0.4, hut[1] + 0.05)], color="series2", width=2.0, smooth=True, dash="dashed")
    c.path([(6.4, 2.0), (7.0, 2.5), (8.0, 2.45), (8.7, 2.0), (8.1, 1.6), (7.0, 1.55)], closed=True, smooth=True, fill=tint(ICE, 0.35), color=ICE, width=0.9)
    c.text((7.55, 2.03), STRUT + "lake")
    house(c, *village, 0.32, "#B45309")
    house(c, village[0] + 0.85, village[1] - 0.2, 0.26, "#B45309")
    house(c, *hut, 0.34, "#64748B")
    ph.person(c, (4.1, 3.4), 0.75)
    ph.person(c, (8.9, 3.0), 0.75)
    c.text((3.3, 3.55), STRUT + "short, steep", pos="left", color="series1", gap=0)
    c.text((9.3, 3.95), STRUT + "long, flat", pos="right", color="series2", gap=0)
    c.text((2.3, 0.45), STRUT + "village", gap=0)
    c.text((4.6, 5.85), STRUT + "hut", pos="left", gap=0)
    for z in (1.0, 5.3):
        c.path([(3.9 if z < 2 else 5.8, z), (12.4, z)], color="muted", width=0.7, dash="dotted")
    c.arrow((12.1, 1.0), (12.1, 5.3), color="ink", width=1.3, both=True)
    c.text((11.95, 3.3), STRUT + "800 m", pos="left", gap=0, halo=True)
    c.text((12.0, 5.75), STRUT + "for both")
