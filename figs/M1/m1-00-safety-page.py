"""M1, The kit and the rules, fig:m1-safety-page. The rules of the two home labs in eight small pictures."""

import math

from _m1_00 import WRONG, tint

from chb.figlib import FULL, figure

COLOURS = "real"
EDGE, SKIN, CLOTH, GLASS, WOOD, BAND = "#5A6470", "#F1D3B8", tint("#5B8DB8", 0.6), "#BFD9EC", "#E3D5C0", "#C98B4A"
WORDS = [("no small child,", "no animal"), ("only an adult", "cuts"), ("glasses on,", "for everybody"), ("salt water:", "do not drink"),
         ("nothing is warmed,", "no flame"), ("only the bag", "pulls the band"), ("latex: skin itches,", "put it away"), ("two numbers", "on the wall")]


def no(c, x, y, r=1.0):
    c.circle((x, y), r, color=WRONG, width=1.8)
    u = r * math.cos(math.pi / 4)
    c.segment((x - u, y + u), (x + u, y - u), color=WRONG, width=1.8)


def person(c, x, y, k=1.0):
    """A person with the middle of the body at (x, y). k is the size."""
    c.circle((x, y + 0.42 * k), 0.29 * k, fill=SKIN, color=EDGE, width=1.2)
    c.polygon([(x - 0.2 * k, y + 0.1 * k), (x + 0.2 * k, y + 0.1 * k), (x + 0.32 * k, y - 0.43 * k), (x - 0.32 * k, y - 0.43 * k)], fill=CLOTH, color=EDGE, width=1.2)
    for s in (-1, 1):
        c.segment((x + s * 0.13 * k, y - 0.43 * k), (x + s * 0.13 * k, y - 0.7 * k), color=EDGE, width=1.6)


def goggles(c, x, y, k=1.0):
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.62 * k - 0.5 * k, y - 0.38 * k, x + s * 0.62 * k + 0.5 * k, y + 0.37 * k, 0.25 * k, fill=tint("#5B8DB8", 0.85), color=EDGE, width=1.5)
        c.path([(x + s * 1.12 * k, y + 0.12 * k), (x + s * 1.45 * k, y + 0.27 * k)], color=EDGE, width=1.5)
    c.segment((x - 0.12 * k, y + 0.05 * k), (x + 0.12 * k, y + 0.05 * k), color=EDGE, width=1.5)


def oval(c, x, y, a, b, **kw):
    c.path([(x + a * math.cos(2 * math.pi * k / 48), y + b * math.sin(2 * math.pi * k / 48)) for k in range(49)], **kw)


@figure("m1-00-safety-page", size=(FULL, 2.75), kind="drawing",
        alt="Eight small pictures. A small child, crossed out. A large person with a pair of scissors. Safety glasses. A bowl of water with a cup beside it, and the cup is crossed out. A pot over a flame, crossed out. "
            "A rubber band that hangs from a bar and carries a paper bag over a cushion. A hand with a rubber band and red spots on the skin. A sheet with a line for the poison centre and one for the emergency number.")
def eight(c):
    at = [(2.0 + 4.0 * (i % 4), 5.4 - 3.7 * (i // 4)) for i in range(8)]
    for (x, y), (a, b) in zip(at, WORDS, strict=True):
        c.text((x, y - 0.55), r"\strut " + a, size="small", gap=0)
        c.text((x, y - 1.02), r"\strut " + b, size="small", gap=0)
    mid = [(x, y + 0.9) for x, y in at]

    x, y = mid[0]
    person(c, x, y)
    no(c, x, y)

    x, y = mid[1]
    person(c, x - 0.7, y + 0.05, 1.35)
    for s in (-1, 1):                                             # the scissors: two blades and two rings
        c.segment((x + 0.62 - s * 0.16, y - 0.3), (x + 0.62 + s * 0.2, y + 0.75), color=EDGE, width=2.2)
        c.circle((x + 0.62 - s * 0.24, y - 0.48), 0.2, color=WRONG, width=1.8)

    goggles(c, *mid[2])

    x, y = mid[3]
    c.polygon([(x - 1.35, y + 0.15), (x + 0.15, y + 0.15), (x - 0.12, y - 0.6), (x - 1.08, y - 0.6)], fill=GLASS, color=None)
    c.path([(x - 1.47, y + 0.45), (x - 1.08, y - 0.6), (x - 0.12, y - 0.6), (x + 0.27, y + 0.45)], color=EDGE, width=1.6)
    c.polygon([(x + 0.68, y + 0.3), (x + 1.24, y + 0.3), (x + 1.16, y - 0.42), (x + 0.76, y - 0.42)], fill=GLASS, color=EDGE, width=1.3)
    no(c, x + 0.96, y - 0.06, 0.62)

    x, y = mid[4]
    c.polygon([(x - 0.55, y + 0.05), (x + 0.55, y + 0.05), (x + 0.55, y + 0.6), (x - 0.55, y + 0.6)], fill="#D5D9DE", color=EDGE, width=1.3)
    for s in (-1, 1):
        c.segment((x + s * 0.55, y + 0.42), (x + s * 0.78, y + 0.42), color=EDGE, width=2.0)
    for dx in (-0.32, 0.0, 0.32):
        for k, ink in ((0.42, "#E8833A"), (0.22, "#F7D774")):
            left = [(x + dx - 0.36 * k * math.sin(math.pi * u ** 0.6), y - 0.62 + 1.3 * k * u) for u in [i / 24 for i in range(25)]]
            c.polygon(left + [(2 * (x + dx) - a, b) for a, b in reversed(left)], fill=ink, color=None)
    no(c, x, y)

    x, y = mid[5]
    c.segment((x - 1.0, y + 0.95), (x + 1.0, y + 0.95), color=EDGE, width=2.4)
    oval(c, x, y + 0.5, 0.11, 0.45, color=BAND, width=2.2)
    c.path([(x - 0.27, y - 0.28), (x, y + 0.06), (x + 0.27, y - 0.28)], color=EDGE, width=1.1)
    c.polygon([(x - 0.32, y - 0.28), (x + 0.32, y - 0.28), (x + 0.28, y - 0.66), (x - 0.28, y - 0.66)], fill=WOOD, color=EDGE, width=1.2)
    c.rounded_rect(x - 0.85, y - 1.02, x + 0.85, y - 0.78, 0.1, fill=CLOTH, color=EDGE, width=1.1)

    x, y = mid[6]
    c.rounded_rect(x - 0.45, y - 0.75, x + 0.4, y + 0.2, 0.18, fill=SKIN, color=EDGE, width=1.2)
    for k, high in enumerate((0.72, 0.85, 0.8, 0.6)):
        c.rounded_rect(x - 0.45 + 0.2125 * k, y - 0.05, x - 0.2375 + 0.2125 * k, y + high, 0.1, fill=SKIN, color=EDGE, width=1.2)
    c.polygon([(x - 0.42, y - 0.1), (x + 0.37, y - 0.1), (x + 0.37, y + 0.1), (x - 0.42, y + 0.1)], fill=SKIN, color=None)
    c.polygon([(x + 0.37, y - 0.45), (x + 0.75, y - 0.02), (x + 0.6, y + 0.12), (x + 0.33, y - 0.12)], fill=SKIN, color=EDGE, width=1.2)
    oval(c, x - 0.03, y - 0.05, 0.56, 0.13, color=BAND, width=2.2)
    for dx, dy in ((-0.25, -0.35), (-0.02, -0.5), (0.2, -0.32), (0.0, -0.28), (-0.2, -0.58)):
        c.circle((x + dx, y + dy), 0.045, fill=WRONG, color=WRONG, width=0.4)

    x, y = mid[7]
    c.polygon([(x - 1.2, y - 0.8), (x + 1.2, y - 0.8), (x + 1.2, y + 0.95), (x - 1.2, y + 0.95)], fill="white", color=EDGE, width=1.2)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        c.text((x, y + dy), r"\strut " + word, size="small", gap=0)
        c.segment((x - 0.7, y + dy - 0.42), (x + 0.7, y + dy - 0.42), color="ink", width=0.9)
    c.view(0, 16, 0.45, 7.6)
