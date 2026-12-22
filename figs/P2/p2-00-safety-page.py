"""P2, The kit and the safety page, fig:p2-safety-page. The eight rules of the home labs as small pictures."""

import math

from chb.figlib import FULL, figure, tint

COLOURS = "real"
RED, WATER, GLASS = "#B3261E", tint("#5B8DB8", 0.7), "#5A6470"
WORDS = [("glasses on,", "all the time"), ("no lid where", "gas comes out"), ("no lab cup", "back to the kitchen"),
         ("no cleaning", "product, ever"), ("no flame", "near the lab"), ("warm water,", "50 °C at most"),
         ("no battery in", "salt water"), ("the number", "on the wall")]


def cup(c, x, y, w=1.3, h=1.3, level=0.6):
    c.polygon([(x - w / 2 + 0.03, y), (x + w / 2 - 0.03, y), (x + w / 2 - 0.03, y + level), (x - w / 2 + 0.03, y + level)], fill=WATER, color=None)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color=GLASS, width=1.3)


def bottle(c, x, y, h=1.5):
    c.polygon([(x - 0.42, y), (x + 0.42, y), (x + 0.42, y + 0.65 * h), (x + 0.16, y + 0.8 * h), (x + 0.16, y + h), (x - 0.16, y + h),
               (x - 0.16, y + 0.8 * h), (x - 0.42, y + 0.65 * h)], fill="white", color=GLASS, width=1.2)


def no(c, x, y, r=1.02):
    c.circle((x, y), r, color=RED, width=1.8)
    c.segment((x - r * math.cos(0.785), y + r * math.sin(0.785)), (x + r * math.cos(0.785), y - r * math.sin(0.785)), color=RED, width=1.8)


def flame(c, x, y):
    """A drop with its point up and a small one inside."""
    for k, colour in ((1.0, "#E08A1E"), (0.5, "#F7D26A")):
        pts = [(k * 0.62 * math.sin(t) * math.sin(t / 2) ** 1.6, k * (0.72 + 0.72 * math.cos(t))) for t in [2 * math.pi * i / 60 for i in range(60)]]
        c.path([(x + u, y + v) for u, v in pts], closed=True, fill=colour, color=None)


@figure("p2-00-safety-page", size=(FULL, 2.9), kind="drawing",
        alt="Eight small pictures. Safety glasses. An open cup next to a closed bottle that is crossed out. A lab cup away from a plate, "
            "crossed out. A bottle of a cleaning product, crossed out. A flame, crossed out. A cup with a thermometer. A battery with two "
            "wires in a cup of salt water, crossed out. A sheet with a telephone number.")
def page(c):
    at = [(2.1 + 3.55 * (i % 4), 5.4 - 3.7 * (i // 4)) for i in range(8)]
    for i, ((x, y), (a, b)) in enumerate(zip(at, WORDS, strict=True)):
        c.text((x, y - 0.55), f"{i + 1}  {a}", size="small", gap=0)
        c.text((x, y - 0.98), b, size="small", gap=0)

    x, y = at[0]
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.62 - 0.5, y + 0.55, x + s * 0.62 + 0.5, y + 1.3, 0.25, fill=tint("#5B8DB8", 0.85), color=GLASS, width=1.5)
        c.path([(x + s * 1.12, y + 1.05), (x + s * 1.45, y + 1.2)], color=GLASS, width=1.5)
    c.segment((x - 0.12, y + 0.98), (x + 0.12, y + 0.98), color=GLASS, width=1.5)

    x, y = at[1]
    cup(c, x - 0.95, y + 0.15)
    bottle(c, x + 0.85, y + 0.15)
    c.rounded_rect(x + 0.63, y + 1.6, x + 1.07, y + 1.82, 0.05, fill=GLASS, color=None)
    no(c, x + 0.85, y + 0.95)

    x, y = at[2]
    cup(c, x - 0.45, y + 0.35, w=0.75, h=0.95, level=0.5)
    c.path([(x + 0.05, y + 0.75), (x + 0.4, y + 0.5), (x + 0.95, y + 0.5), (x + 1.3, y + 0.75)], color=GLASS, width=1.4)
    c.circle((x + 0.67, y + 0.85), 0.25, fill="#D9543C", color=None)
    no(c, x + 0.1, y + 0.9)

    x, y = at[3]
    bottle(c, x, y + 0.15)
    for dy in (0.42, 0.62, 0.82):
        c.segment((x - 0.24, y + dy), (x + 0.24, y + dy), color=GLASS, width=0.8)
    no(c, x, y + 0.9)

    x, y = at[4]
    flame(c, x, y + 0.2)
    no(c, x, y + 0.9)

    x, y = at[5]
    cup(c, x, y + 0.15, level=0.8)
    c.segment((x + 0.15, y + 0.4), (x + 0.45, y + 1.8), color=GLASS, width=1.8)
    c.circle((x + 0.15, y + 0.4), 0.1, fill=RED, color=None)

    x, y = at[6]
    cup(c, x, y + 0.15, w=1.2, h=0.8, level=0.55)
    c.rounded_rect(x - 0.4, y + 1.25, x + 0.35, y + 1.6, 0.04, fill="white", color=GLASS, width=1.1)
    c.rounded_rect(x + 0.35, y + 1.35, x + 0.44, y + 1.5, 0.02, fill=GLASS, color=None)
    c.path([(x - 0.4, y + 1.42), (x - 0.55, y + 1.42), (x - 0.3, y + 0.4)], color="ink", width=0.9)
    c.path([(x + 0.44, y + 1.42), (x + 0.58, y + 1.42), (x + 0.3, y + 0.4)], color="ink", width=0.9)
    no(c, x, y + 0.9)

    x, y = at[7]
    c.polygon([(x - 0.95, y + 0.1), (x + 0.95, y + 0.1), (x + 0.95, y + 1.8), (x - 0.95, y + 1.8)], fill="white", color=GLASS, width=1.2)
    c.text((x, y + 1.35), "poison", size="small", gap=0)
    c.text((x, y + 0.95), "centre", size="small", gap=0)
    c.segment((x - 0.65, y + 0.45), (x + 0.65, y + 0.45), color="ink", width=0.9)
    c.view(0, 15, 0.45, 7.45)
