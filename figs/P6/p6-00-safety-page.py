"""P6, The kit and the rules, fig:p6-safety-page. The rules of the home labs in eight small pictures."""

import math

from _p6 import WAY, square, tint

from chb.figlib import FULL, figure

COLOURS = "real"
RED, EDGE, SKIN, CLOTH, GLASS = "#B3261E", "#5A6470", "#F1D3B8", tint("#5B8DB8", 0.6), "#BFD9EC"
WORDS = [("no small child,", "no animal"), ("an adult beside", "a child"), ("count the pieces", "before and after"), ("nothing stays", "on the floor"),
         ("nobody drinks", "salt water"), ("never into", "the freezer"), ("the battery lid", "stays closed"), ("two numbers", "on the wall")]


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


def cup(c, x, y, w, h, full=0.55):
    c.polygon([(x - 0.36 * w, y), (x + 0.36 * w, y), (x + (0.36 + 0.14 * full) * w, y + full * h), (x - (0.36 + 0.14 * full) * w, y + full * h)], fill=GLASS, color=None)
    c.path([(x - w / 2, y + h), (x - 0.36 * w, y), (x + 0.36 * w, y), (x + w / 2, y + h)], color=EDGE, width=1.4)


@figure("p6-00-safety-page", size=(FULL, 2.95), kind="drawing",
        alt="Eight small pictures. A small child, crossed out. A large person beside a small one. Six squares of paper in a row with a tick. Beads on a floor under a shoe, crossed out. A cup of salt water, crossed out. "
            "A freezer with a snowflake, crossed out. A pocket scale from below, with a screw on the lid of its battery. A sheet with a line for the poison centre and one for the emergency number.")
def eight(c):
    at = [(2.0 + 4.0 * (i % 4), 5.6 - 4.1 * (i // 4)) for i in range(8)]
    for (x, y), (a, b) in zip(at, WORDS, strict=True):
        c.text((x, y - 0.55), r"\strut " + a, size="small", gap=0)
        c.text((x, y - 1.05), r"\strut " + b, size="small", gap=0)
    mid = [(x, y + 1.0) for x, y in at]

    x, y = mid[0]
    person(c, x, y)
    no(c, x, y)

    x, y = mid[1]
    person(c, x - 0.5, y + 0.1, 1.35)
    person(c, x + 0.55, y - 0.27, 0.85)

    x, y = mid[2]
    for i in range(6):
        square(c, x - 1.35 + 0.95 * (i % 3), y - 0.75 + 0.8 * (i // 3), i % 2 == 0, a=0.55, colour=WAY)
    c.path([(x + 1.35, y - 0.1), (x + 1.55, y - 0.35), (x + 1.95, y + 0.4)], color="#0F6868", width=2.0)

    x, y = mid[3]
    c.segment((x - 1.3, y - 0.62), (x + 1.3, y - 0.62), color=EDGE, width=1.4)
    c.polygon([(x - 0.55, y - 0.32), (x + 0.75, y - 0.32), (x + 0.75, y - 0.1), (x + 0.3, y + 0.05), (x - 0.02, y + 0.42), (x - 0.55, y + 0.42)], fill=CLOTH, color=EDGE, width=1.2)
    for u in (-0.95, -0.38, 0.1, 0.55, 1.0):
        c.circle((x + u, y - 0.48), 0.13, fill="#F2C879", color=EDGE, width=0.8)
    no(c, x, y)

    x, y = mid[4]
    cup(c, x, y - 0.6, 0.95, 1.15)
    no(c, x, y)

    x, y = mid[5]
    c.rounded_rect(x - 0.52, y - 0.72, x + 0.52, y + 0.72, 0.08, fill="white", color=EDGE, width=1.3)
    for k in range(3):
        u, v = 0.36 * math.cos(math.pi * k / 3 + math.pi / 6), 0.36 * math.sin(math.pi * k / 3 + math.pi / 6)
        c.segment((x - u, y - v), (x + u, y + v), color="#5B8DB8", width=1.8)
    no(c, x, y)

    x, y = mid[6]
    c.rounded_rect(x - 1.15, y - 0.75, x + 1.15, y + 0.75, 0.16, fill="#D5D9DE", color=EDGE, width=1.4)
    for a in (-0.95, 0.95):
        for b in (-0.55, 0.55):
            c.circle((x + a, y + b), 0.08, n=16, fill="#4B5563", color=None)
    c.rounded_rect(x - 0.55, y - 0.4, x + 0.55, y + 0.4, 0.1, fill="#EEF0F2", color=EDGE, width=1.4)
    c.circle((x + 0.34, y), 0.13, n=24, fill="white", color=EDGE, width=1.2)
    c.segment((x + 0.26, y - 0.07), (x + 0.42, y + 0.07), color=EDGE, width=1.2)

    x, y = mid[7]
    c.polygon([(x - 1.4, y - 0.8), (x + 1.4, y - 0.8), (x + 1.4, y + 0.95), (x - 1.4, y + 0.95)], fill="white", color=EDGE, width=1.2)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        c.text((x, y + dy), r"\strut " + word, size="small", gap=0)
        c.segment((x - 0.8, y + dy - 0.42), (x + 0.8, y + dy - 0.42), color="ink", width=0.9)
    c.view(0, 16, 0.1, 7.9)
