"""A3, The kit and the rules, fig:a3-safety-page. The rules of the home labs in eight small pictures."""

import math

from _a3 import ANALYTE, STRUT, tint

from chb.figlib import FULL, figure

COLOURS = "real"
RED, EDGE, SKIN, CLOTH, WATER = "#B3261E", "#5A6470", "#F1D3B8", tint("#5B8DB8", 0.6), "#BFD9EC"
SUN, WOOD = "#F2C230", "#E3D5C0"
WORDS = [("no child under", "six, no animal"), ("an adult", "at the table"), ("glasses on", "with food colour"), ("never the sun,", "never a laser"),
         ("a white screen or", "a covered lamp"), ("cups on a tray,", "no cable near"), ("this is", "not a drink"), ("two numbers", "on the wall")]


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


def cup(c, x, y, w, h, full=0.55, fill=WATER):
    c.polygon([(x - 0.36 * w, y), (x + 0.36 * w, y), (x + (0.36 + 0.14 * full) * w, y + full * h), (x - (0.36 + 0.14 * full) * w, y + full * h)], fill=fill, color=None)
    c.path([(x - w / 2, y + h), (x - 0.36 * w, y), (x + 0.36 * w, y), (x + w / 2, y + h)], color=EDGE, width=1.4)


def field(c, x0, y0, x1, y1, fill="white", width=1.2):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=EDGE, width=width)


@figure("a3-00-safety-page", size=(FULL, 2.9), kind="drawing",
        alt="Eight small pictures. A small child, crossed out. A large person behind a table with a cup. Safety glasses. The sun and a pointer with a red beam, crossed out. A phone with a white screen beside a lamp that stands "
            "behind a sheet of white paper. Two cups on a tray, and a plug on a cable far from them, crossed out. A cup with coloured water and a label that says LAB. A sheet with a line for the poison centre and a line for the emergency number.")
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
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.62 - 0.5, y - 0.38, x + s * 0.62 + 0.5, y + 0.37, 0.25, fill=tint("#5B8DB8", 0.85), color=EDGE, width=1.5)
        c.path([(x + s * 1.12, y + 0.12), (x + s * 1.45, y + 0.27)], color=EDGE, width=1.5)
    c.segment((x - 0.12, y + 0.05), (x + 0.12, y + 0.05), color=EDGE, width=1.5)

    x, y = mid[3]
    c.circle((x, y + 0.3), 0.24, fill=SUN, color=EDGE, width=1.0)
    for a in range(0, 360, 45):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((x + 0.33 * u, y + 0.3 + 0.33 * v), (x + 0.48 * u, y + 0.3 + 0.48 * v), color=EDGE, width=1.2)
    field(c, x - 0.68, y - 0.5, x - 0.18, y - 0.32, "#4B5563")
    c.segment((x - 0.16, y - 0.41), (x + 0.75, y - 0.41), color=RED, width=1.4, dash="dashed")
    no(c, x, y)

    x, y = mid[4]
    c.rounded_rect(x - 1.3, y - 0.8, x - 0.4, y + 0.8, 0.1, fill="#4B5563", color=EDGE, width=1.2)
    field(c, x - 1.21, y - 0.62, x - 0.49, y + 0.62, "white", 0.8)
    c.circle((x + 0.95, y + 0.25), 0.3, fill="#FBF3CF", color=EDGE, width=1.2)
    field(c, x + 0.83, y - 0.2, x + 1.07, y - 0.04, "#D5D9DE", 1.0)
    c.segment((x + 0.95, y - 0.2), (x + 0.95, y - 0.72), color=EDGE, width=1.6)
    c.segment((x + 0.65, y - 0.74), (x + 1.25, y - 0.74), color=EDGE, width=2.0)
    field(c, x + 0.2, y - 0.75, x + 0.3, y + 0.8, "white")

    x, y = mid[5]
    c.path([(x - 1.35, y - 0.42), (x - 1.25, y - 0.65), (x + 0.45, y - 0.65), (x + 0.55, y - 0.42)], color=EDGE, width=2.0)
    cup(c, x - 0.85, y - 0.62, 0.62, 0.85)
    cup(c, x + 0.05, y - 0.62, 0.62, 0.85, fill=tint(ANALYTE, 0.55))
    field(c, x + 0.8, y + 0.45, x + 1.2, y + 0.75, "#D5D9DE")
    for d in (0.92, 1.08):
        c.segment((x + d, y + 0.45), (x + d, y + 0.27), color=EDGE, width=1.4)
    c.segment((x + 1.0, y + 0.75), (x + 1.0, y + 0.98), color=EDGE, width=1.8)
    no(c, x + 1.0, y + 0.6, 0.45)

    x, y = mid[6]
    cup(c, x, y - 0.8, 1.35, 1.65, 0.6, tint(ANALYTE, 0.55))
    field(c, x - 0.42, y - 0.35, x + 0.42, y + 0.15, "white", 0.8)
    c.text((x, y - 0.1), STRUT + "LAB", size="small", gap=0)

    x, y = mid[7]
    field(c, x - 1.15, y - 0.8, x + 1.15, y + 0.95)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        c.text((x, y + dy), STRUT + word, size="small", gap=0)
        c.segment((x - 0.7, y + dy - 0.42), (x + 0.7, y + dy - 0.42), color="ink", width=0.9)
    c.view(0, 15, 0.45, 7.6)
