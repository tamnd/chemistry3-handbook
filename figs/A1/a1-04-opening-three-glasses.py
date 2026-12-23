"""A1, Chapter 4, fig:spc-opening. Lemonade, a packet against lime and a bag for blood, with one powder in each."""

import math

from _a1_04 import STRUT, W, page, places

from chb.figlib import FULL, figure

COLOURS = "real"
EDGE = "#5B6472"


def label(c, x, y, w, lines, h=0.95):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, fill="white", color=EDGE, width=0.7)
    for k, t in enumerate(lines):
        c.text((x, y + 0.42 * ((len(lines) - 1) / 2 - k)), STRUT + t)


@figure("a1-04-opening-three-glasses", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="On a table stand a bottle of lemonade with a glass, and a packet of descaler beside a kettle. On the right a clear plastic bag hangs on a stand. "
            "Bottle, packet and bag each have a label with the words citric acid.")
def opening(c):
    page(c, FULL, 2.7)
    c.polygon([(0, 0.2), (W, 0.2), (W, 0.75), (0, 0.75)], fill="#E9DCC6", color=None)
    c.segment((0, 0.75), (W, 0.75), color="#A98F63", width=1.0)
    # the bottle of lemonade and a glass
    c.path([(0.75, 0.75), (0.75, 4.0), (1.25, 4.9), (1.25, 5.75), (1.95, 5.75), (1.95, 4.9), (2.45, 4.0), (2.45, 0.75)], color=EDGE, width=1.0,
           closed=True, fill="#F2F6F7")
    c.polygon([(0.8, 0.8), (0.8, 3.98), (1.29, 4.85), (1.91, 4.85), (2.4, 3.98), (2.4, 0.8)], fill="#F5EDA6", color=None)
    c.polygon([(1.18, 5.7), (2.02, 5.7), (2.02, 6.15), (1.18, 6.15)], fill="#D9A21B", color=EDGE, width=0.8)
    label(c, 1.6, 2.5, 2.2, ("lemonade", "citric acid"))
    c.polygon([(3.08, 0.8), (3.0, 2.55), (4.2, 2.55), (4.12, 0.8)], fill="#F5EDA6", color=None)
    c.path([(2.95, 3.1), (3.05, 0.78), (4.15, 0.78), (4.25, 3.1)], color=EDGE, width=1.0)
    for x, y in places(9, (3.25, 1.0, 3.95, 2.4), 0.25, 4):
        c.circle((x, y), 0.05, n=12, fill="white", color="#C8B84A", width=0.4)
    # the packet and the kettle
    c.polygon([(5.2, 0.75), (5.2, 4.1), (7.5, 4.1), (7.5, 0.75)], fill="#DCEBE4", color=EDGE, width=1.0)
    c.polygon([(5.2, 4.1), (5.45, 4.45), (7.25, 4.45), (7.5, 4.1)], fill="#C3DDD1", color=EDGE, width=1.0)
    label(c, 6.35, 2.55, 2.1, ("descaler", "citric acid"))
    c.polygon([(8.05, 0.75), (7.95, 1.5), (8.25, 2.75), (9.25, 2.75), (9.6, 1.5), (9.5, 0.75)], fill="#C7CCD3", color=EDGE, width=1.0)
    c.path([(9.55, 1.75), (10.05, 2.6), (10.2, 2.55), (9.6, 1.35)], fill="#C7CCD3", color=EDGE, width=1.0, closed=True)
    c.path([(8.2 + 0.55 * (1 - math.cos(t)), 2.75 + 0.85 * math.sin(t)) for t in [math.pi * k / 24 for k in range(25)]], color="#374151", width=2.4)
    # the bag on its stand
    c.segment((10.95, 0.75), (10.95, 6.3), color="#8A929E", width=2.2)
    c.segment((10.4, 0.8), (11.5, 0.8), color="#8A929E", width=2.6)
    c.path([(10.95, 6.3), (12.2, 6.3), (12.2, 6.1)], color="#8A929E", width=1.6)
    c.rounded_rect(11.2, 2.3, 13.3, 5.9, 0.3, fill="#EEF5FA", color=EDGE, width=1.0)
    c.polygon([(11.28, 2.55), (11.28, 5.0), (13.22, 5.0), (13.22, 2.55), (13.0, 2.37), (11.5, 2.37)], fill="#DCEBF5", color=None)
    c.circle((12.2, 6.0), 0.1, n=16, fill="white", color=EDGE, width=0.8)
    c.path([(12.25, 2.3), (12.25, 1.7), (12.0, 1.2), (12.6, 0.95), (13.4, 1.0)], color="#7FA6C0", width=2.0)
    label(c, 12.25, 3.75, 1.95, ("for blood", "citric acid"))
