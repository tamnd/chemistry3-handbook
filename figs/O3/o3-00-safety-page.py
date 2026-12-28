"""O3, The kit and the rules: the rules of the home labs in eight small pictures."""

import math

from _o3_14_draw import FULL, figure, tint, words

COLOURS = "real"
RED, EDGE, SKIN, CLOTH, WOOD = "#B3261E", "#5A6470", "#F1D3B8", tint("#5B8DB8", 0.6), "#E3D5C0"
WORDS = [("no child under", "six, no animal"), ("two people, one", "is an adult"), ("glasses on when", "the page says so"), ("nothing goes", "into the mouth"),
         ("count the small", "things twice"), ("2 or 3 cm:", "nothing flies"), ("string is short, wire", "far from sockets"), ("two numbers", "on the wall")]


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


def bean(c, x, y, r=0.15, fill="#E6CF9C"):
    c.circle((x, y), r, fill=fill, color=EDGE, width=0.9)


@figure("o3-00-safety-page", size=(FULL, 2.9), kind="drawing",
        alt="Eight small pictures. A small child, crossed out. Two people behind a table, one of them large. Safety glasses. A cup and beans, crossed out. "
            "Six small things in a row with the numbers 1 to 6. A ruler at the edge of a table that moves a little way up and down. A short piece of "
            "string of at most 50 cm, and a bent wire at a socket, crossed out. A sheet with a line for the poison centre and a line for the emergency number.")
def eight(c):
    at = [(2.1 + 3.55 * (i % 4), 5.4 - 3.7 * (i // 4)) for i in range(8)]
    for (x, y), (a, b) in zip(at, WORDS, strict=True):
        words(c, x, y - 0.55, a, size="small")
        words(c, x, y - 0.98, b, size="small")
    mid = [(x, y + 0.9) for x, y in at]

    x, y = mid[0]
    person(c, x, y)
    no(c, x, y)

    x, y = mid[1]
    person(c, x - 0.6, y + 0.3, 1.2)
    person(c, x + 0.55, y + 0.1, 0.85)
    field(c, x - 1.3, y - 0.42, x + 1.3, y - 0.26, WOOD)
    c.polygon([(x - 1.12, y - 0.95), (x + 1.12, y - 0.95), (x + 1.12, y - 0.44), (x - 1.12, y - 0.44)], fill="white", color=None)
    for s in (-1, 1):
        c.segment((x + s * 1.1, y - 0.42), (x + s * 1.1, y - 0.95), color=EDGE, width=2.0)

    x, y = mid[2]
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.62 - 0.5, y - 0.38, x + s * 0.62 + 0.5, y + 0.37, 0.25, fill=tint("#5B8DB8", 0.85), color=EDGE, width=1.5)
        c.path([(x + s * 1.12, y + 0.12), (x + s * 1.45, y + 0.27)], color=EDGE, width=1.5)
    c.segment((x - 0.12, y + 0.05), (x + 0.12, y + 0.05), color=EDGE, width=1.5)

    x, y = mid[3]
    c.polygon([(x - 0.62, y + 0.25), (x - 0.5, y - 0.5), (x - 0.02, y - 0.5), (x + 0.1, y + 0.25)], fill="#BFD9EC", color=EDGE, width=1.3)
    for u, v in ((0.35, -0.38), (0.62, -0.1), (0.4, 0.1)):
        bean(c, x + u, y + v, 0.13)
    no(c, x, y)

    x, y = mid[4]
    for k in range(6):
        u = x - 1.2 + 0.48 * k
        bean(c, u, y + 0.2, 0.18, ("#E6CF9C", "#C9CED6")[k > 2])
        words(c, u, y - 0.3, str(k + 1), size="small")

    x, y = mid[5]
    field(c, x - 1.35, y - 0.5, x - 0.3, y - 0.28, WOOD)
    c.segment((x - 1.1, y - 0.5), (x - 1.1, y - 0.95), color=EDGE, width=2.0)
    for turn, ink, dash in ((-9, "muted", "dashed"), (9, "muted", "dashed"), (0, EDGE, "solid")):
        a = math.radians(turn)
        c.segment((x - 0.3, y - 0.2), (x - 0.3 + 1.35 * math.cos(a), y - 0.2 + 1.35 * math.sin(a)), color=ink, width=3.0 if dash == "solid" else 1.2, dash=dash)
    c.segment((x - 0.95, y - 0.2), (x - 0.3, y - 0.2), color=EDGE, width=3.0)
    c.arrow((x + 1.25, y - 0.45), (x + 1.25, y + 0.05), color="ink", width=0.9, both=True)

    x, y = mid[6]
    c.path([(x - 1.2 + 0.06 * k, y + 0.45 + 0.1 * math.sin(k * 0.6)) for k in range(41)], color="#8A6A2B", width=2.0)
    words(c, x, y + 0.85, "at most 50 cm", size="small")
    field(c, x - 0.05, y - 0.75, x + 0.75, y + 0.05, "#EEF0F3")
    for s in (-1, 1):
        c.circle((x + 0.35 + s * 0.16, y - 0.35), 0.07, fill=EDGE, color=EDGE, width=0.6)
    c.path([(x + 0.19, y - 0.35), (x - 0.3, y - 0.2), (x - 0.5, y - 0.55), (x - 0.85, y - 0.4)], color="#B87333", width=1.8)
    no(c, x + 0.1, y - 0.35, 0.5)

    x, y = mid[7]
    field(c, x - 1.15, y - 0.8, x + 1.15, y + 0.95)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        words(c, x, y + dy, word, size="small")
        c.segment((x - 0.7, y + dy - 0.42), (x + 0.7, y + dy - 0.42), color="ink", width=0.9)
    c.view(0, 15, 0.45, 7.6)
