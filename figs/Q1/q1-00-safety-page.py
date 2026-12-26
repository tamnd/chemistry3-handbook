"""Q1, The kit and the rules, fig:q1-safety-page. The rules of the two labs with lamps and with bands in ten small pictures."""

import math

from _q1_00 import tint

from chb.figlib import FULL, figure

COLOURS = "real"
RED, EDGE, SKIN, CLOTH, METAL, SALT = "#B3261E", "#5A6470", "#F1D3B8", tint("#5B8DB8", 0.6), "#C9CED4", "#F3F1EA"
WORDS = [("no child under six,", "no pet"), ("an adult", "at the table"), ("resistor first,", "never without"), ("no mains, no 9 V,", "no button cell"), ("look at the paper,", "not at the lamp"),
         ("glasses on,", "face to the side"), ("no hand", "stretches a band"), ("the battery lid", "stays shut"), ("nobody eats", "the salt"), ("two numbers", "on the wall")]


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


def led(c, x, y, k=1.0, turn=0.0):
    """A red LED with its middle at (x, y). Its light goes along +x, turned by `turn`."""
    def at(p):
        return (x + k * (p[0] * math.cos(turn) - p[1] * math.sin(turn)), y + k * (p[0] * math.sin(turn) + p[1] * math.cos(turn)))
    for b in (-0.13, 0.13):
        c.segment(at((-0.3, b)), at((-0.95, b)), color=EDGE, width=1.4)
    c.polygon([at(p) for p in ((-0.3, -0.3), (0.12, -0.3), *((0.12 + 0.3 * math.cos(t), 0.3 * math.sin(t)) for t in [math.pi * (i / 12 - 0.5) for i in range(13)]), (0.12, 0.3), (-0.3, 0.3))],
              fill="#EF5350", color="#8E1B1B", width=1.0)


def rays(c, x, y, turn=0.0, k=1.0):
    for b in (-0.35, 0, 0.35):
        a = turn + b
        c.path([(x + 0.5 * k * math.cos(a), y + 0.5 * k * math.sin(a)), (x + 0.95 * k * math.cos(a), y + 0.95 * k * math.sin(a))], color="#EF5350", width=1.1, arrow="->")


@figure("q1-00-safety-page", size=(FULL, 2.75), kind="drawing",
        alt="Ten small pictures. A small child, crossed out. A large person behind a table. A small lamp with a striped resistor in its wire. A wall socket, a block battery and a flat round cell, crossed out. A small lamp that shines on a sheet of paper, "
            "and an eye above it that looks at the paper. Safety glasses. Two hands that pull a band, crossed out. A pocket scale from below, with a screw on the lid of its battery. A spoon with salt, crossed out. "
            "A sheet with a line for the poison centre and one for the emergency number.")
def ten(c):
    at = [(1.6 + 3.2 * (i % 5), 5.4 - 3.7 * (i // 5)) for i in range(10)]
    for (x, y), (a, b) in zip(at, WORDS, strict=True):
        c.text((x, y - 0.55), r"\strut " + a, size="small", gap=0)
        c.text((x, y - 1.02), r"\strut " + b, size="small", gap=0)
    mid = [(x, y + 0.9) for x, y in at]

    x, y = mid[0]
    person(c, x, y)
    no(c, x, y)

    x, y = mid[1]
    person(c, x, y + 0.3, 1.2)
    c.polygon([(x - 1.3, y - 0.42), (x + 1.3, y - 0.42), (x + 1.3, y - 0.26), (x - 1.3, y - 0.26)], fill="#E3D5C0", color=EDGE, width=1.2)
    c.polygon([(x - 1.12, y - 0.95), (x + 1.12, y - 0.95), (x + 1.12, y - 0.42), (x - 1.12, y - 0.42)], fill="white", color=None)
    for s in (-1, 1):
        c.segment((x + s * 1.1, y - 0.42), (x + s * 1.1, y - 0.95), color=EDGE, width=2.0)

    x, y = mid[2]
    c.segment((x - 1.35, y + 0.13), (x + 0.1, y + 0.13), color=EDGE, width=1.4)
    c.segment((x - 1.35, y - 0.13), (x + 0.1, y - 0.13), color=EDGE, width=1.4)
    c.rounded_rect(x - 1.05, y - 0.05, x - 0.15, y + 0.31, 0.12, fill="#E3CFA4", color=EDGE, width=1.0)
    for i, ink in enumerate(("#7A4A21", "#111111", "#7A4A21", "#C9A227")):
        a = x - 0.9 + 0.16 * i + (0.06 if i == 3 else 0)
        c.polygon([(a, y - 0.04), (a + 0.07, y - 0.04), (a + 0.07, y + 0.3), (a, y + 0.3)], fill=ink, color=None)
    led(c, x + 0.6, y)

    x, y = mid[3]
    c.rounded_rect(x - 0.95, y - 0.1, x - 0.1, y + 0.72, 0.1, fill="white", color=EDGE, width=1.1)
    for s in (-1, 1):
        c.circle((x - 0.525 + 0.17 * s, y + 0.31), 0.07, n=16, fill=EDGE, color=None)
    c.rounded_rect(x + 0.18, y - 0.35, x + 0.72, y + 0.5, 0.05, fill="#3A3F45", color=EDGE, width=1.0)
    for a in (0.32, 0.58):
        c.circle((x + a, y + 0.56), 0.08, n=16, fill=METAL, color=EDGE, width=0.8)
    c.text((x + 0.45, y + 0.07), "9 V", size="tiny", color="white", gap=0)
    c.circle((x - 0.35, y - 0.52), 0.25, fill=METAL, color=EDGE, width=1.0)
    c.text((x - 0.35, y - 0.52), "+", size="tiny", gap=0)
    no(c, x, y)

    x, y = mid[4]
    c.polygon([(x + 0.85, y - 0.8), (x + 1.35, y - 0.6), (x + 1.35, y + 0.55), (x + 0.85, y + 0.35)], fill="white", color=EDGE, width=1.1)
    c.circle((x + 1.1, y - 0.18), 0.17, fill="#F8B4B0", color=None)
    led(c, x - 0.45, y - 0.35)
    rays(c, x - 0.45, y - 0.35)
    e = (x - 0.75, y + 0.6)
    upper = [(e[0] + 0.42 * u, e[1] + 0.22 * (1 - u * u)) for u in [i / 8 - 1 for i in range(17)]]
    c.polygon(upper + [(a, 2 * e[1] - b) for a, b in reversed(upper)], fill="white", color=EDGE, width=1.1)
    c.circle((e[0] + 0.12, e[1]), 0.12, n=20, fill="#3A3F45", color=None)
    c.path([(x - 0.2, y + 0.58), (x + 0.72, y + 0.12)], color=EDGE, width=0.9, dash="dashed", arrow="->")

    x, y = mid[5]
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.62 - 0.5, y - 0.38, x + s * 0.62 + 0.5, y + 0.37, 0.25, fill=tint("#5B8DB8", 0.85), color=EDGE, width=1.5)
        c.path([(x + s * 1.12, y + 0.12), (x + s * 1.45, y + 0.27)], color=EDGE, width=1.5)
    c.segment((x - 0.12, y + 0.05), (x + 0.12, y + 0.05), color=EDGE, width=1.5)

    x, y = mid[6]
    c.rounded_rect(x - 0.62, y - 0.16, x + 0.62, y + 0.16, 0.15, color="#C77A33", width=2.4)
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.8 - 0.24, y - 0.28, x + s * 0.8 + 0.24, y + 0.28, 0.2, fill=SKIN, color=EDGE, width=1.2)
    no(c, x, y)

    x, y = mid[7]
    c.rounded_rect(x - 1.15, y - 0.75, x + 1.15, y + 0.75, 0.16, fill="#D5D9DE", color=EDGE, width=1.4)
    for a in (-0.95, 0.95):
        for b in (-0.55, 0.55):
            c.circle((x + a, y + b), 0.08, n=16, fill="#4B5563", color=None)
    c.rounded_rect(x - 0.55, y - 0.4, x + 0.55, y + 0.4, 0.1, fill="#EEF0F2", color=EDGE, width=1.4)
    c.circle((x + 0.34, y), 0.13, n=24, fill="white", color=EDGE, width=1.2)
    c.segment((x + 0.26, y - 0.07), (x + 0.42, y + 0.07), color=EDGE, width=1.2)

    x, y = mid[8]
    c.segment((x + 0.2, y), (x + 1.25, y + 0.42), color=EDGE, width=2.6)
    c.polygon([(x - 0.72, y + 0.02), (x - 0.5, y + 0.3), (x - 0.22, y + 0.42), (x + 0.05, y + 0.3), (x + 0.26, y + 0.02)], fill=SALT, color=EDGE, width=0.8)
    c.polygon([(x - 0.23 + 0.5 * math.cos(t), y + 0.02 + 0.32 * math.sin(t)) for t in [math.pi * (1 + i / 16) for i in range(17)]], fill=METAL, color=EDGE, width=1.2)
    no(c, x, y)

    x, y = mid[9]
    c.polygon([(x - 1.2, y - 0.8), (x + 1.2, y - 0.8), (x + 1.2, y + 0.95), (x - 1.2, y + 0.95)], fill="white", color=EDGE, width=1.2)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        c.text((x, y + dy), r"\strut " + word, size="small", gap=0)
        c.segment((x - 0.7, y + dy - 0.42), (x + 0.7, y + dy - 0.42), color="ink", width=0.9)
    c.view(0, 16, 0.45, 7.6)
