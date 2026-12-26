"""P5, The kit and the rules, fig:p5-safety-page. The rules of the labs in eight small pictures."""

import math

from _p5 import STRUT, tint

from chb.figlib import FULL, figure

COLOURS = "real"
RED, EDGE, SKIN, CLOTH = "#B3261E", "#5A6470", "#F1D3B8", tint("#5B8DB8", 0.6)
SUN, WOOD, LEAF, GLASS = "#F2C230", "#E3D5C0", "#5E9B4B", tint("#5B8DB8", 0.85)
WORDS = [("no child under", "six, no animal"), ("an adult", "at the table"), ("never the sun,", "never a laser"), ("a covered lamp,", "half a metre away"),
         ("the leaf at the slit,", "never on the lamp"), ("a thick glass,", "a soft tap"), ("no gas from this", "book at home"), ("two numbers", "on the wall")]


def no(c, x, y, r=1.0):
    c.circle((x, y), r, color=RED, width=1.8)
    u = r * math.cos(math.pi / 4)
    c.segment((x - u, y + u), (x + u, y - u), color=RED, width=1.8)


def person(c, x, y, k=1.0):
    """A person with the middle of the body at (x, y). k is the size."""
    c.circle((x, y + 0.42 * k), 0.29 * k, fill=SKIN, color=EDGE, width=1.2)
    c.polygon([(x - 0.2 * k, y + 0.1 * k), (x + 0.2 * k, y + 0.1 * k), (x + 0.32 * k, y - 0.43 * k), (x - 0.32 * k, y - 0.43 * k)], fill=CLOTH, color=EDGE, width=1.2)
    for s in (-1, 1):
        c.segment((x + s * 0.13 * k, y - 0.43 * k), (x + s * 0.13 * k, y - 0.7 * k), color=EDGE, width=1.6)


def field(c, x0, y0, x1, y1, fill="white", width=1.2):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=EDGE, width=width)


def lamp(c, x, y):
    """A lamp on a foot, with a white cover. (x, y) is the middle of the cover."""
    c.segment((x, y - 0.3), (x, y - 0.8), color=EDGE, width=1.6)
    c.segment((x - 0.28, y - 0.82), (x + 0.28, y - 0.82), color=EDGE, width=2.0)
    c.circle((x, y), 0.34, fill="#FBF3CF", color=EDGE, width=1.2)


@figure("p5-00-safety-page", size=(FULL, 2.9), kind="drawing",
        alt="Eight small pictures. A small child, crossed out. A large person behind a table. The sun and a pointer with a red beam, crossed out. A box with a slit, and a covered lamp half a metre away. A leaf that lies at the slit of the box. "
            "A thick glass on a folded towel, with a wooden spoon beside it. A steel bottle for gas, crossed out. A sheet with a line for the poison centre and a line for the emergency number.")
def eight(c):
    at = [(2.1 + 3.55 * (i % 4), 5.4 - 3.7 * (i // 4)) for i in range(8)]
    for (x, y), (a, b) in zip(at, WORDS, strict=True):
        c.text((x, y - 0.55), STRUT + a, size="small", gap=0)
        c.text((x, y - 0.98), STRUT + b, size="small", gap=0)
    mid = [(x, y + 0.9) for x, y in at]

    x, y = mid[0]
    person(c, x, y)
    no(c, x, y)

    x, y = mid[1]
    person(c, x, y + 0.3, 1.2)
    field(c, x - 1.3, y - 0.42, x + 1.3, y - 0.26, WOOD)
    c.polygon([(x - 1.12, y - 0.95), (x + 1.12, y - 0.95), (x + 1.12, y - 0.44), (x - 1.12, y - 0.44)], fill="white", color=None)
    for s in (-1, 1):
        c.segment((x + s * 1.1, y - 0.42), (x + s * 1.1, y - 0.95), color=EDGE, width=2.0)

    x, y = mid[2]
    c.circle((x, y + 0.3), 0.24, fill=SUN, color=EDGE, width=1.0)
    for a in range(0, 360, 45):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((x + 0.33 * u, y + 0.3 + 0.33 * v), (x + 0.48 * u, y + 0.3 + 0.48 * v), color=EDGE, width=1.2)
    field(c, x - 0.68, y - 0.5, x - 0.18, y - 0.32, "#4B5563")
    c.segment((x - 0.16, y - 0.41), (x + 0.75, y - 0.41), color=RED, width=1.4, dash="dashed")
    no(c, x, y)

    x, y = mid[3]
    field(c, x - 1.4, y - 0.4, x - 0.35, y + 0.3, "#D9CBB4")
    c.segment((x - 0.35, y - 0.2), (x - 0.35, y + 0.1), color="white", width=2.6)
    lamp(c, x + 1.0, y)
    c.arrow((x - 0.3, y - 0.62), (x + 0.66, y - 0.62), color=EDGE, width=1.0, both=True)

    x, y = mid[4]
    field(c, x - 1.4, y - 0.4, x - 0.1, y + 0.4, "#D9CBB4")
    c.segment((x - 0.1, y - 0.25), (x - 0.1, y + 0.25), color="white", width=2.6)
    c.path([(x + 0.05 + 0.16 * math.sin(math.pi * k / 20), y - 0.62 + 1.24 * k / 20) for k in range(21)]
           + [(x + 0.05 - 0.06 * math.sin(math.pi * k / 20), y + 0.62 - 1.24 * k / 20) for k in range(21)], closed=True, color=EDGE, width=0.9, fill=LEAF)
    lamp(c, x + 1.15, y)

    x, y = mid[5]
    c.rounded_rect(x - 1.3, y - 0.85, x + 0.7, y - 0.62, 0.1, fill=tint("#B45309", 0.75), color=EDGE, width=1.0)
    c.path([(x - 0.85, y + 0.6), (x - 0.72, y - 0.6), (x + 0.12, y - 0.6), (x + 0.25, y + 0.6)], color=EDGE, width=2.4, fill=GLASS)
    c.segment((x + 0.62, y + 0.12), (x + 1.35, y + 0.85), color=WOOD, width=4.0)
    c.circle((x + 0.5, y), 0.17, fill=WOOD, color=EDGE, width=1.0)

    x, y = mid[6]
    c.rounded_rect(x - 0.3, y - 0.75, x + 0.3, y + 0.4, 0.2, fill="#D5D9DE", color=EDGE, width=1.3)
    field(c, x - 0.1, y + 0.4, x + 0.1, y + 0.62, "#9AA5B1", 1.0)
    c.segment((x - 0.22, y + 0.68), (x + 0.22, y + 0.68), color=EDGE, width=2.0)
    no(c, x, y)

    x, y = mid[7]
    field(c, x - 1.15, y - 0.8, x + 1.15, y + 0.95)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        c.text((x, y + dy), STRUT + word, size="small", gap=0)
        c.segment((x - 0.7, y + dy - 0.42), (x + 0.7, y + dy - 0.42), color="ink", width=0.9)
    c.view(0, 15, 0.45, 7.6)
