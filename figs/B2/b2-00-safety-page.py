"""B2, The kit and the rules, fig:b2-safety-page. The rules of the labs in eight small pictures."""

import math

from _b2 import STRUT, tint

from chb.figlib import FULL, figure

COLOURS = "real"
RED, EDGE, SKIN, CLOTH, WATER = "#B3261E", "#5A6470", "#F1D3B8", tint("#5B8DB8", 0.6), "#BFD9EC"
WOOD, YEAST, CARD = "#E3D5C0", "#E9D3A6", "#D9C7A3"
WORDS = [("no child under", "six, no animal"), ("an adult, from the", "first to the last step"), ("yeast in an open cup,", "never under a lid"), ("water of at most", "40 °C, no stove"),
         ("this is", "not a drink"), ("count the", "small things"), ("a closed packet", "stays closed"), ("two numbers", "on the wall")]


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


def cup(c, x, y, w, h, full=0.55, foam=0.0, fill=WATER):
    """A cup with its bottom at y. full and foam are the shares of its height that water and foam take."""
    def half(t):
        return (0.36 + 0.14 * t) * w
    for a, b, ink in ((0, full, fill), (full, full + foam, YEAST)):
        if b > a:
            c.polygon([(x - half(a), y + a * h), (x + half(a), y + a * h), (x + half(b), y + b * h), (x - half(b), y + b * h)], fill=ink, color=None)
    c.path([(x - w / 2, y + h), (x - 0.36 * w, y), (x + 0.36 * w, y), (x + w / 2, y + h)], color=EDGE, width=1.4)


@figure("b2-00-safety-page", size=(FULL, 2.9), kind="drawing",
        alt="Eight small pictures. A small child, crossed out. A large person behind a table with a cup. An open cup with foam, and beside it a cup with a lid, crossed out. A cup with a thermometer whose scale ends at 40. A cup with a label that "
            "says LAB. Four counters beside the number 4. A food packet with a closed top. A sheet with a line for the poison centre and a line for the emergency number.")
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
    person(c, x - 0.35, y + 0.3, 1.2)
    field(c, x - 1.3, y - 0.42, x + 1.3, y - 0.26, WOOD)
    c.polygon([(x - 1.12, y - 0.95), (x + 1.12, y - 0.95), (x + 1.12, y - 0.44), (x - 1.12, y - 0.44)], fill="white", color=None)
    for s in (-1, 1):
        c.segment((x + s * 1.1, y - 0.42), (x + s * 1.1, y - 0.95), color=EDGE, width=2.0)
    cup(c, x + 0.75, y - 0.26, 0.5, 0.55)

    x, y = mid[2]
    cup(c, x - 0.8, y - 0.75, 0.95, 1.35, 0.5, 0.3)
    cup(c, x + 0.75, y - 0.75, 0.95, 1.35, 0.5, 0.3)
    field(c, x + 0.2, y + 0.6, x + 1.3, y + 0.78, "#9CA3AF")
    no(c, x + 0.75, y - 0.05, 0.8)

    x, y = mid[3]
    cup(c, x - 0.25, y - 0.8, 1.3, 1.45, 0.7)
    c.rounded_rect(x - 0.13, y - 0.55, x + 0.13, y + 0.95, 0.12, fill="white", color=EDGE, width=1.2)
    c.circle((x, y - 0.45), 0.17, fill=RED, color=RED, width=0.8)
    c.segment((x, y - 0.45), (x, y + 0.4), color=RED, width=2.2)
    c.segment((x + 0.13, y + 0.4), (x + 0.5, y + 0.4), color=EDGE, width=1.2)
    c.text((x + 0.55, y + 0.4), STRUT + "40 °C", pos="right", size="small", gap=2)

    x, y = mid[4]
    cup(c, x, y - 0.8, 1.35, 1.65, 0.6, 0.15)
    field(c, x - 0.42, y - 0.35, x + 0.42, y + 0.15, "white", 0.8)
    c.text((x, y - 0.1), STRUT + "LAB", size="small", gap=0)

    x, y = mid[5]
    for u, v in ((-1.05, -0.4), (-0.35, -0.4), (-1.05, 0.3), (-0.35, 0.3)):
        c.circle((x + u, y + v), 0.27, fill=CARD, color=EDGE, width=1.3)
    c.text((x + 0.8, y - 0.05), "4", size="Large", gap=0)

    x, y = mid[6]
    c.polygon([(x - 0.6, y - 0.8), (x + 0.6, y - 0.8), (x + 0.6, y + 0.6), (x - 0.6, y + 0.6)], fill=tint("#B45309", 0.75), color=EDGE, width=1.3)
    c.polygon([(x - 0.6, y + 0.6), (x + 0.6, y + 0.6), (x + 0.6, y + 0.82), (x - 0.6, y + 0.82)], fill=tint("#B45309", 0.45), color=EDGE, width=1.3)
    field(c, x - 0.42, y - 0.62, x + 0.42, y + 0.25, "white", 0.8)
    for k in range(3):
        c.segment((x - 0.3, y + 0.05 - 0.24 * k), (x + 0.02, y + 0.05 - 0.24 * k), color=EDGE, width=1.2)
        c.segment((x + 0.16, y + 0.05 - 0.24 * k), (x + 0.3, y + 0.05 - 0.24 * k), color=EDGE, width=1.2)

    x, y = mid[7]
    field(c, x - 1.15, y - 0.8, x + 1.15, y + 0.95)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        c.text((x, y + dy), STRUT + word, size="small", gap=0)
        c.segment((x - 0.7, y + dy - 0.42), (x + 0.7, y + dy - 0.42), color="ink", width=0.9)
    c.view(0, 15, 0.45, 7.6)
