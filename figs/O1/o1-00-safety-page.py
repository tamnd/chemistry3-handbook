"""O1, The kit and the safety page, fig:o1-safety-page. The eight rules of the home labs as small pictures."""

import math

from _o1 import STRUT

from chb.figlib import FULL, figure, tint

COLOURS = "real"
RED, WATER, GLASS = "#B3261E", tint("#5B8DB8", 0.7), "#5A6470"
CLAY = "#7FA7A0"
WORDS = [("glasses on,", "for everybody"), ("nothing here", "is food"), ("no small child,", "no animal"), ("no flame,", "water 50 °C at most"),
         ("no cleaning", "product, ever"), ("points away", "from the palm"), ("ask about", "allergies first"), ("the number", "on the wall")]


def cup(c, x, y, w=1.3, h=1.3, level=0.6, fill=WATER):
    c.polygon([(x - w / 2 + 0.03, y), (x + w / 2 - 0.03, y), (x + w / 2 - 0.03, y + level), (x - w / 2 + 0.03, y + level)], fill=fill, color=None)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color=GLASS, width=1.3)


def no(c, x, y, r=1.02):
    c.circle((x, y), r, color=RED, width=1.8)
    c.segment((x - r * math.cos(0.785), y + r * math.sin(0.785)), (x + r * math.cos(0.785), y - r * math.sin(0.785)), color=RED, width=1.8)


def flame(c, x, y):
    """A drop with its point up and a small one inside."""
    for k, colour in ((1.0, "#E08A1E"), (0.5, "#F7D26A")):
        pts = [(k * 0.62 * math.sin(t) * math.sin(t / 2) ** 1.6, k * (0.72 + 0.72 * math.cos(t))) for t in [2 * math.pi * i / 60 for i in range(60)]]
        c.path([(x + u, y + v) for u, v in pts], closed=True, fill=colour, color=None)


@figure("o1-00-safety-page", size=(FULL, 2.9), kind="drawing",
        alt="Eight small pictures. Safety glasses. A cup with a label that says lab, not food. A small child and a cat, crossed out. A flame, crossed "
            "out. A bottle of a cleaning product, crossed out. A toothpick that goes into a ball of clay on the table. A question mark over a "
            "carrot. A sheet with the words poison centre and a line for the number.")
def page(c):
    at = [(2.1 + 3.55 * (i % 4), 5.4 - 3.7 * (i // 4)) for i in range(8)]
    for i, ((x, y), (a, b)) in enumerate(zip(at, WORDS, strict=True)):
        c.text((x, y - 0.55), f"{STRUT}{i + 1}  {a}", size="small", gap=0)
        c.text((x, y - 0.98), STRUT + b, size="small", gap=0)

    x, y = at[0]
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.62 - 0.5, y + 0.55, x + s * 0.62 + 0.5, y + 1.3, 0.25, fill=tint("#5B8DB8", 0.85), color=GLASS, width=1.5)
        c.path([(x + s * 1.12, y + 1.05), (x + s * 1.45, y + 1.2)], color=GLASS, width=1.5)
    c.segment((x - 0.12, y + 0.98), (x + 0.12, y + 0.98), color=GLASS, width=1.5)

    x, y = at[1]
    cup(c, x, y + 0.1, w=2.3, h=1.7, level=1.45, fill=tint("#D9A441", 0.6))
    c.rounded_rect(x - 1.05, y + 0.3, x + 1.05, y + 1.25, 0.06, fill="white", color=GLASS, width=1.0)
    c.text((x, y + 1.0), "LAB,", size="small", gap=0)
    c.text((x, y + 0.57), "NOT FOOD", size="small", gap=0)

    x, y = at[2]
    c.circle((x - 0.38, y + 1.4), 0.24, fill="white", color="ink", width=1.2)
    c.polygon([(x - 0.38, y + 1.14), (x - 0.72, y + 0.55), (x - 0.04, y + 0.55)], fill=tint("#5B8DB8", 0.5), color="ink", width=1.1)
    for s in (-0.14, 0.14):
        c.segment((x - 0.38 + s, y + 0.55), (x - 0.38 + s, y + 0.2), color="ink", width=1.2)
    c.segment((x - 0.52, y + 0.92), (x - 0.88, y + 0.8), color="ink", width=1.1)
    c.segment((x - 0.24, y + 0.92), (x + 0.08, y + 0.8), color="ink", width=1.1)
    u = x + 0.45
    c.path([(u + 0.28 * math.cos(t), y + 0.46 + 0.27 * math.sin(t)) for t in [2 * math.pi * i / 40 for i in range(40)]], closed=True, fill="#8A8F98", color=None)
    c.circle((u, y + 0.88), 0.2, fill="#8A8F98", color=None)
    for s in (-1, 1):
        c.polygon([(u + s * 0.19, y + 0.95), (u + s * 0.17, y + 1.2), (u + s * 0.03, y + 1.06)], fill="#8A8F98", color=None)
    c.path([(u + 0.24, y + 0.3), (u + 0.42, y + 0.36), (u + 0.38, y + 0.62)], color="#8A8F98", width=1.8)
    no(c, x, y + 0.85)

    x, y = at[3]
    flame(c, x, y + 0.2)
    no(c, x, y + 0.9)

    x, y = at[4]
    c.polygon([(x - 0.42, y + 0.15), (x + 0.42, y + 0.15), (x + 0.42, y + 1.12), (x + 0.16, y + 1.35), (x + 0.16, y + 1.65), (x - 0.16, y + 1.65),
               (x - 0.16, y + 1.35), (x - 0.42, y + 1.12)], fill="white", color=GLASS, width=1.2)
    for dy in (0.42, 0.62, 0.82):
        c.segment((x - 0.24, y + dy), (x + 0.24, y + dy), color=GLASS, width=0.8)
    no(c, x, y + 0.9)

    x, y = at[5]
    c.segment((x - 1.35, y + 0.15), (x + 1.35, y + 0.15), color=GLASS, width=1.6)
    c.circle((x, y + 0.6), 0.45, fill=CLAY, color=GLASS, width=1.0)
    c.segment((x + 0.1, y + 0.82), (x + 0.62, y + 1.85), color="#B98B4E", width=2.2)
    c.path([(x + 0.95, y + 1.6), (x + 0.62, y + 0.95)], color=GLASS, width=1.2, arrow="->")

    x, y = at[6]
    c.polygon([(x - 0.95, y + 0.3), (x + 0.3, y + 0.92), (x + 0.48, y + 0.56)], fill="#E08A1E", color=None)
    for q in ((0.95, 1.15), (1.08, 0.86), (0.98, 0.58)):
        c.segment((x + 0.4, y + 0.74), (x + q[0], y + q[1]), color="#4D7C0F", width=1.8)
    c.text((x - 0.45, y + 1.35), "?", color=RED, size="large", gap=0)

    x, y = at[7]
    c.polygon([(x - 0.95, y + 0.1), (x + 0.95, y + 0.1), (x + 0.95, y + 1.8), (x - 0.95, y + 1.8)], fill="white", color=GLASS, width=1.2)
    c.text((x, y + 1.35), "poison", size="small", gap=0)
    c.text((x, y + 0.95), "centre", size="small", gap=0)
    c.segment((x - 0.65, y + 0.45), (x + 0.65, y + 0.45), color="ink", width=0.9)
    c.view(0, 15, 0.45, 7.45)
