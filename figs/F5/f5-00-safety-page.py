"""F5, The kit and the rules, fig:f5-safety-page. The ten rules of the home labs in ten small pictures, in the order of the text."""

import math

from _f5_00 import tint

from chb.figlib import FULL, figure

COLOURS = "real"
RED, EDGE, SKIN, CLOTH, GLASS, BLUE, WOOD = "#B3261E", "#5A6470", "#F1D3B8", tint("#5B8DB8", 0.6), "#BFD9EC", "#2F62C4", "#E3D5C0"
WORDS = [("an adult", "at the table"), ("no small child", "in the room"), ("50 °C at most,", "from the tap"), ("the computer on", "another table"), ("glasses on,", "old clothes"),
         ("nobody drinks", "from the lab"), ("the phone flat,", "on a low board"), ("the battery lid", "stays shut"), ("broken glass: an", "adult, in shoes"), ("no real wheel", "in flashing light")]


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


def cup(c, x, y, w, h, full=0.55, fill=GLASS):
    c.polygon([(x - 0.36 * w, y), (x + 0.36 * w, y), (x + (0.36 + 0.14 * full) * w, y + full * h), (x - (0.36 + 0.14 * full) * w, y + full * h)], fill=fill, color=None)
    c.path([(x - w / 2, y + h), (x - 0.36 * w, y), (x + 0.36 * w, y), (x + w / 2, y + h)], color=EDGE, width=1.4)


def table(c, x, y, half):
    c.polygon([(x - half, y - 0.14), (x + half, y - 0.14), (x + half, y), (x - half, y)], fill=WOOD, color=EDGE, width=1.0)
    for s in (-1, 1):
        c.segment((x + s * (half - 0.14), y - 0.14), (x + s * (half - 0.14), y - 0.62), color=EDGE, width=1.6)


@figure("f5-00-safety-page", size=(FULL, 2.75), kind="drawing",
        alt="Ten small pictures. A large person behind a table with a cup. A small child, crossed out. A thermometer in a cup with a mark at 50 degrees. A cup on one table and a computer on another. Safety glasses. A glass with blue water, crossed out. "
            "A phone on a flat board across two low piles of books, over a dish. A thermometer from behind, with a screw on the lid of its battery. A broken glass with a brush and a pan. A wheel with coloured parts below a flashing lamp, crossed out.")
def ten(c):
    at = [(1.6 + 3.2 * (i % 5), 5.4 - 3.7 * (i // 5)) for i in range(10)]
    for (x, y), (a, b) in zip(at, WORDS, strict=True):
        c.text((x, y - 0.55), r"\strut " + a, size="small", gap=0)
        c.text((x, y - 1.02), r"\strut " + b, size="small", gap=0)
    mid = [(x, y + 0.9) for x, y in at]

    x, y = mid[0]
    person(c, x - 0.35, y + 0.3, 1.2)
    c.polygon([(x - 1.12, y - 0.95), (x + 1.12, y - 0.95), (x + 1.12, y - 0.42), (x - 1.12, y - 0.42)], fill="white", color=None)
    table(c, x, y - 0.26, 1.3)
    cup(c, x + 0.75, y - 0.26, 0.5, 0.55)

    x, y = mid[1]
    person(c, x, y)
    no(c, x, y)

    x, y = mid[2]
    cup(c, x - 0.15, y - 0.75, 1.15, 1.2, 0.6)
    c.rounded_rect(x - 0.02, y - 0.6, x + 0.16, y + 0.95, 0.08, fill="white", color=EDGE, width=1.0)
    c.segment((x + 0.07, y - 0.5), (x + 0.07, y + 0.4), color=RED, width=2.4)
    c.segment((x + 0.16, y + 0.6), (x + 0.42, y + 0.6), color=EDGE, width=1.0)
    c.text((x + 0.5, y + 0.6), "50", pos="right", size="small", gap=0)

    x, y = mid[3]
    table(c, x - 0.85, y - 0.2, 0.52)
    cup(c, x - 0.85, y - 0.2, 0.5, 0.55)
    table(c, x + 0.68, y - 0.2, 0.72)
    c.rounded_rect(x + 0.22, y - 0.12, x + 1.14, y + 0.52, 0.06, fill=tint("#5B8DB8", 0.85), color=EDGE, width=1.4)
    c.segment((x + 0.08, y - 0.15), (x + 1.28, y - 0.15), color=EDGE, width=2.2)

    x, y = mid[4]
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.62 - 0.5, y - 0.38, x + s * 0.62 + 0.5, y + 0.37, 0.25, fill=tint("#5B8DB8", 0.85), color=EDGE, width=1.5)
        c.path([(x + s * 1.12, y + 0.12), (x + s * 1.45, y + 0.27)], color=EDGE, width=1.5)
    c.segment((x - 0.12, y + 0.05), (x + 0.12, y + 0.05), color=EDGE, width=1.5)

    x, y = mid[5]
    cup(c, x, y - 0.55, 0.85, 1.1, 0.6, fill=tint(BLUE, 0.45))
    no(c, x, y)

    x, y = mid[6]
    for s in (-1, 1):
        for k, ink in enumerate(("#C9A26B", "#8FA8C9")):
            c.polygon([(x + s * 0.98 - 0.34, y - 0.7 + 0.24 * k), (x + s * 0.98 + 0.34, y - 0.7 + 0.24 * k), (x + s * 0.98 + 0.34, y - 0.46 + 0.24 * k), (x + s * 0.98 - 0.34, y - 0.46 + 0.24 * k)],
                      fill=ink, color=EDGE, width=1.0)
    c.polygon([(x - 1.35, y - 0.22), (x + 1.35, y - 0.22), (x + 1.35, y - 0.08), (x - 1.35, y - 0.08)], fill=WOOD, color=EDGE, width=1.1)
    c.rounded_rect(x - 0.55, y - 0.08, x + 0.55, y + 0.1, 0.06, fill="#4B5563", color=EDGE, width=1.0)
    c.path([(x - 0.46, y - 0.46), (x - 0.36, y - 0.7), (x + 0.36, y - 0.7), (x + 0.46, y - 0.46)], color=EDGE, width=1.4)
    c.segment((x - 0.41, y - 0.6), (x + 0.41, y - 0.6), color=BLUE, width=1.6)

    x, y = mid[7]
    c.rounded_rect(x - 1.15, y - 0.75, x + 1.15, y + 0.75, 0.16, fill="#D5D9DE", color=EDGE, width=1.4)
    c.rounded_rect(x - 0.55, y - 0.4, x + 0.55, y + 0.4, 0.1, fill="#EEF0F2", color=EDGE, width=1.4)
    c.circle((x + 0.34, y), 0.13, n=24, fill="white", color=EDGE, width=1.2)
    c.segment((x + 0.26, y - 0.07), (x + 0.42, y + 0.07), color=EDGE, width=1.2)

    x, y = mid[8]
    for p in (((-1.2, -0.7), (-0.85, -0.7), (-0.75, 0.1), (-0.95, -0.15), (-1.1, 0.25)), ((-0.6, -0.7), (-0.2, -0.7), (-0.35, -0.4)), ((-0.62, -0.2), (-0.4, -0.05), (-0.5, 0.2))):
        c.polygon([(x + a, y + b) for a, b in p], fill=GLASS, color=EDGE, width=1.1)
    c.polygon([(x + 0.1, y - 0.7), (x + 1.2, y - 0.7), (x + 1.2, y - 0.3), (x + 0.95, y - 0.3), (x + 0.95, y - 0.56)], fill="#C9D3DD", color=EDGE, width=1.2)
    c.segment((x + 0.25, y + 0.02), (x + 0.95, y + 0.85), color="#C9A26B", width=4.0)
    c.polygon([(x - 0.12, y - 0.1), (x + 0.32, y - 0.02), (x + 0.3, y + 0.14), (x - 0.02, y + 0.2)], fill="#8A6D4A", color=EDGE, width=1.0)

    x, y = mid[9]
    m, r = (x, y - 0.25), 0.5
    for k in range(6):
        a = [math.pi / 3 * (k + u / 8) for u in range(9)]
        c.polygon([m] + [(m[0] + r * math.cos(v), m[1] + r * math.sin(v)) for v in a], fill=("#F2C230", "#5B8DB8")[k % 2], color=EDGE, width=0.8)
    c.circle((x, y + 0.6), 0.14, n=24, fill="#F7D774", color=EDGE, width=1.0)
    for s in (-1, 1):
        for dy in (-0.12, 0.08):
            c.segment((x + s * 0.24, y + 0.6 + dy * 0.7), (x + s * 0.44, y + 0.6 + dy * 1.6), color="#E8833A", width=1.2)
    no(c, x, y)
    c.view(0, 16, 0.45, 7.6)
