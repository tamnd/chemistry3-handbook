"""P1, The kit and the safety page, fig:p1-safety-page. The nine rules of the home labs as small pictures."""

import math

from _p1_00 import GLASS, RED, WATER_BLUE, flame

from chb.figlib import FULL, figure, tint

COLOURS = "real"
WATER = tint(WATER_BLUE, 0.7)
WORDS = [("glasses on, when", "the box says so"), ("no lid where", "gas comes out"), ("no lab cup", "back to the kitchen"),
         ("no cleaning", "product, ever"), ("no flame but the", "candle of Chapter 5"), ("no table salt", "near the battery"),
         ("never the sun,", "never a laser"), ("small things, far", "from small children"), ("the numbers", "on the wall")]


def cup(c, x, y, w=1.3, h=1.3, level=0.6):
    c.polygon([(x - w / 2 + 0.03, y), (x + w / 2 - 0.03, y), (x + w / 2 - 0.03, y + level), (x - w / 2 + 0.03, y + level)], fill=WATER, color=None)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color=GLASS, width=1.3)


def bottle(c, x, y, h=1.5):
    c.polygon([(x - 0.42, y), (x + 0.42, y), (x + 0.42, y + 0.65 * h), (x + 0.16, y + 0.8 * h), (x + 0.16, y + h), (x - 0.16, y + h),
               (x - 0.16, y + 0.8 * h), (x - 0.42, y + 0.65 * h)], fill="white", color=GLASS, width=1.2)


def no(c, x, y, r=1.02):
    c.circle((x, y), r, color=RED, width=1.8)
    c.segment((x - r * math.cos(0.785), y + r * math.sin(0.785)), (x + r * math.cos(0.785), y - r * math.sin(0.785)), color=RED, width=1.8)


@figure("p1-00-safety-page", size=(FULL, 3.6), kind="drawing",
        alt="Nine small pictures. Safety glasses. An open cup next to a closed bottle that is crossed out. A lab cup beside a plate, "
            "crossed out. A bottle of a cleaning product, crossed out. A flame, crossed out, with a small candle beside it. A shaker of "
            "table salt over a cup with two pencils, crossed out. The sun, crossed out. A coin, a flat battery and a balloon behind a "
            "fence. A sheet with two telephone numbers.")
def page(c):
    at = [(2.5 + 5.0 * (i % 3), 9.1 - 3.75 * (i // 3)) for i in range(9)]
    for i, ((x, y), (a, b)) in enumerate(zip(at, WORDS, strict=True)):
        c.text((x, y - 0.55), f"{i + 1}  {a}", size="small", gap=0)
        c.text((x, y - 0.98), b, size="small", gap=0)

    x, y = at[0]
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.62 - 0.5, y + 0.55, x + s * 0.62 + 0.5, y + 1.3, 0.25, fill=tint(WATER_BLUE, 0.85), color=GLASS, width=1.5)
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
    flame(c, x - 0.6, y + 0.2)
    no(c, x - 0.6, y + 0.9)
    c.segment((x + 0.95, y + 0.1), (x + 1.75, y + 0.1), color=GLASS, width=2.0)
    c.polygon([(x + 1.17, y + 0.15), (x + 1.53, y + 0.15), (x + 1.53, y + 0.95), (x + 1.17, y + 0.95)], fill=tint("#E8D9A8", 0.4), color=GLASS,
              width=0.9)
    c.segment((x + 1.35, y + 0.95), (x + 1.35, y + 1.1), color="ink", width=0.8)
    flame(c, x + 1.35, y + 1.05, 0.42)

    x, y = at[5]
    cup(c, x, y + 0.1, w=1.35, h=0.7, level=0.5)
    for s in (-1, 1):
        c.segment((x + s * 0.3, y + 0.25), (x + s * 0.6, y + 1.05), color=GLASS, width=2.2)
    c.polygon([(x - 0.3, y + 1.45), (x + 0.12, y + 1.75), (x + 0.32, y + 1.48), (x - 0.1, y + 1.18)], fill="white", color=GLASS, width=1.1)
    for u, v in ((-0.27, 1.12), (-0.33, 0.95), (-0.16, 0.98), (-0.24, 0.8)):
        c.point((x + u, y + v), color="ink", r=0.6)
    no(c, x, y + 0.9)

    x, y = at[6]
    c.circle((x, y + 0.9), 0.42, fill="#F2B31E", color=None)
    for k in range(12):
        t = 2 * math.pi * k / 12
        c.segment((x + 0.52 * math.cos(t), y + 0.9 + 0.52 * math.sin(t)), (x + 0.76 * math.cos(t), y + 0.9 + 0.76 * math.sin(t)), color="#F2B31E",
                  width=1.4)
    no(c, x, y + 0.9)

    x, y = at[7]
    c.circle((x - 1.0, y + 1.35), 0.34, fill="#D8A81E", color=GLASS, width=0.9)
    c.circle((x - 0.1, y + 1.35), 0.3, fill=tint(GLASS, 0.6), color=GLASS, width=0.9)
    c.text((x - 0.1, y + 1.35), "+", size="small", gap=0)
    c.circle((x + 0.85, y + 1.42), 0.36, fill="#D9543C", color=None)
    c.path([(x + 0.85, y + 1.06), (x + 0.78, y + 0.88), (x + 0.9, y + 0.75)], color=GLASS, width=0.8)
    for k in range(8):
        u = x - 1.4 + 0.4 * k
        c.polygon([(u - 0.09, y + 0.05), (u + 0.09, y + 0.05), (u + 0.09, y + 0.72), (u, y + 0.86), (u - 0.09, y + 0.72)], fill="white",
                  color=GLASS, width=0.9)
    for v in (0.25, 0.55):
        c.segment((x - 1.55, y + v), (x + 1.55, y + v), color=GLASS, width=0.9)

    x, y = at[8]
    c.polygon([(x - 1.4, y + 0.1), (x + 1.4, y + 0.1), (x + 1.4, y + 1.8), (x - 1.4, y + 1.8)], fill="white", color=GLASS, width=1.2)
    for word, v in (("emergency", 1.5), ("poison centre", 0.8)):
        c.text((x, y + v), word, size="small", gap=0)
        c.segment((x - 0.8, y + v - 0.36), (x + 0.8, y + v - 0.36), color="ink", width=0.8)
    c.view(0, 15, 0.4, 11.15)
