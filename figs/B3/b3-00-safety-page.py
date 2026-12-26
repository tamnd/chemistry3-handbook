"""B3, The kit and the rules, fig:b3-safety-page. The rules of the labs in eight small pictures."""

import math

from _b3 import STRUT, tint

from chb.figlib import FULL, figure

COLOURS = "real"
RED, EDGE, SKIN, CLOTH = "#B3261E", "#5A6470", "#F1D3B8", tint("#5B8DB8", 0.6)
WOOD, CARD, STEEL, BAG = "#E3D5C0", "#D9C7A3", "#C9D1D9", "#E8DCC2"
WORDS = [("no child under", "six, no animal"), ("a child cuts only", "beside an adult"), ("count the", "small things"), ("never a", "plastic bag"),
         ("not round a neck,", "wrist or finger"), ("strips go into the", "waste paper today"), ("data of no", "person you know"), ("two numbers", "on the wall")]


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


def scissors(c, x, y, k=1.0):
    """Scissors that point to the right, with the screw at (x, y)."""
    for s in (-1, 1):
        c.polygon([(x - 0.1 * k, y - s * 0.09 * k), (x + 0.95 * k, y + s * 0.3 * k), (x + 0.1 * k, y + s * 0.13 * k)], fill=STEEL, color=EDGE, width=1.0)
        c.segment((x, y), (x - 0.32 * k, y + s * 0.2 * k), color=EDGE, width=2.0)
        c.circle((x - 0.5 * k, y + s * 0.28 * k), 0.2 * k, fill="white", color=EDGE, width=2.0)
    c.circle((x, y), 0.05 * k, fill=EDGE, color=EDGE, width=0.8)


@figure("b3-00-safety-page", size=(FULL, 2.9), kind="drawing",
        alt="Eight small pictures. A small child, crossed out. A large and a small person behind a table with scissors. A die, a coin and two pieces of paper beside the number 4. A bag of thin plastic, crossed out. A strip of paper around a wrist, "
            "crossed out. Paper strips above a basket. A sheet with the letters A, C, G, T and the word data, and beside it a person, crossed out. A sheet with a line for the poison centre and a line for the emergency number.")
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
    person(c, x - 0.75, y + 0.3, 1.2)
    person(c, x + 0.05, y + 0.12, 0.85)
    c.polygon([(x - 1.12, y - 0.95), (x + 1.12, y - 0.95), (x + 1.12, y - 0.44), (x - 1.12, y - 0.44)], fill="white", color=None)
    field(c, x - 1.3, y - 0.42, x + 1.3, y - 0.26, WOOD)
    for s in (-1, 1):
        c.segment((x + s * 1.1, y - 0.42), (x + s * 1.1, y - 0.95), color=EDGE, width=2.0)
    scissors(c, x + 0.78, y - 0.02, 0.5)

    x, y = mid[2]
    c.rounded_rect(x - 1.25, y + 0.1, x - 0.65, y + 0.7, 0.08, fill="white", color=EDGE, width=1.3)
    for u, v in ((-1.1, 0.25), (-0.95, 0.4), (-0.8, 0.55)):
        c.circle((x + u, y + v), 0.055, fill=EDGE, color=None)
    c.circle((x - 0.1, y + 0.4), 0.3, fill=CARD, color=EDGE, width=1.3)
    field(c, x - 1.25, y - 0.65, x - 0.65, y - 0.3)
    field(c, x - 0.4, y - 0.65, x + 0.2, y - 0.3)
    c.text((x + 0.85, y - 0.05), "4", size="Large", gap=0)

    x, y = mid[3]
    c.path([(x - 0.55, y + 0.35), (x - 0.5, y + 0.8), (x - 0.2, y + 0.8), (x - 0.15, y + 0.35)], color=EDGE, width=1.4)
    c.path([(x + 0.15, y + 0.35), (x + 0.2, y + 0.8), (x + 0.5, y + 0.8), (x + 0.55, y + 0.35)], color=EDGE, width=1.4)
    c.polygon([(x - 0.6, y + 0.35), (x + 0.6, y + 0.35), (x + 0.68, y - 0.7), (x - 0.68, y - 0.7)], fill=tint("#7DB7E8", 0.8), color=EDGE, width=1.3)
    no(c, x, y)

    x, y = mid[4]
    c.polygon([(x - 0.95, y - 0.28), (x + 0.2, y - 0.22), (x + 0.2, y + 0.22), (x - 0.95, y + 0.28)], fill=SKIN, color=EDGE, width=1.2)
    c.rounded_rect(x + 0.15, y - 0.33, x + 0.62, y + 0.33, 0.12, fill=SKIN, color=EDGE, width=1.2)
    for k in range(4):
        c.rounded_rect(x + 0.55, y - 0.32 + 0.165 * k, x + 0.93, y - 0.19 + 0.165 * k, 0.06, fill=SKIN, color=EDGE, width=1.0)
    field(c, x - 0.42, y - 0.36, x - 0.14, y + 0.36, "white", 1.4)
    no(c, x, y)

    x, y = mid[5]
    c.polygon([(x - 0.62, y + 0.05), (x + 0.62, y + 0.05), (x + 0.46, y - 0.85), (x - 0.46, y - 0.85)], fill=BAG, color=EDGE, width=1.3)
    for k in range(1, 4):
        c.segment((x - 0.62 + 0.31 * k, y + 0.05), (x - 0.46 + 0.23 * k, y - 0.85), color=EDGE, width=0.7)
    for u, v, a in ((-0.3, 0.55, 25), (0.25, 0.7, -35), (0.1, 0.32, 8)):
        p, q = 0.42 * math.cos(math.radians(a)), 0.42 * math.sin(math.radians(a))
        c.polygon([(x + u - p, y + v - q), (x + u + p, y + v + q), (x + u + p - 0.17 * q, y + v + q + 0.17 * p), (x + u - p - 0.17 * q, y + v - q + 0.17 * p)], fill="white", color=EDGE, width=1.0)

    x, y = mid[6]
    field(c, x - 1.25, y - 0.75, x - 0.05, y + 0.85)
    c.text((x - 0.65, y + 0.5), STRUT + "data", size="small", gap=0)
    for k, row in enumerate(("GATC", "TTAG", "CCAA")):
        c.text((x - 0.65, y + 0.08 - 0.3 * k), STRUT + row, size="small", gap=0)
    person(c, x + 0.68, y + 0.05, 0.75)
    no(c, x + 0.68, y + 0.05, 0.62)

    x, y = mid[7]
    field(c, x - 1.15, y - 0.8, x + 1.15, y + 0.95)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        c.text((x, y + dy), STRUT + word, size="small", gap=0)
        c.segment((x - 0.7, y + dy - 0.42), (x + 0.7, y + dy - 0.42), color="ink", width=0.9)
    c.view(0, 15, 0.45, 7.6)
