"""P7, The kit and the rules, fig:p7-safety-page. The rules of the home labs in ten small pictures."""

import math

from _p7_00 import tint

from chb.figlib import FULL, figure

COLOURS = "real"
RED, EDGE, SKIN, CLOTH, GLASS = "#B3261E", "#5A6470", "#F1D3B8", tint("#5B8DB8", 0.6), "#BFD9EC"
COPPER, ZINC = "#B8703F", "#A9B4BD"
WORDS = [("no small child,", "no animal"), ("an adult", "at the table"), ("glasses on,", "for everybody"), ("no battery at", "a box of water"), ("the box is open,", "no flame"),
         ("volts, and", "never amperes"), ("a resistor", "between the poles"), ("no lithium,", "no button cell"), ("no body", "in the loop"), ("two numbers", "on the wall")]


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


def box(c, x, y, w, h, full=0.6, strips=True):
    """An open box of water with its lower middle at (x, y), and two strips that look out of it."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + full * h), (x - w / 2, y + full * h)], fill=GLASS, color=None)
    if strips:
        for s, ink in ((-1, ZINC), (1, COPPER)):
            c.polygon([(x + s * 0.3 * w - 0.07, y + 0.12), (x + s * 0.3 * w + 0.07, y + 0.12), (x + s * 0.3 * w + 0.07, y + 1.3 * h), (x + s * 0.3 * w - 0.07, y + 1.3 * h)], fill=ink, color=EDGE, width=0.8)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color=EDGE, width=1.4)


def battery(c, x, y, w=1.1, h=0.42):
    """A battery that lies, with its plus end at the right."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.06, fill="#D5D9DE", color=EDGE, width=1.2)
    c.polygon([(x + w / 2, y - 0.09), (x + w / 2 + 0.1, y - 0.09), (x + w / 2 + 0.1, y + 0.09), (x + w / 2, y + 0.09)], fill=EDGE, color=EDGE, width=0.8)
    c.text((x + w / 2 - 0.2, y), "+", size="small", gap=0)
    c.text((x - w / 2 + 0.2, y), "−", size="small", gap=0)


@figure("p7-00-safety-page", size=(FULL, 2.75), kind="drawing",
        alt="Ten small pictures. A small child, crossed out. A large person behind a table with a box. Safety glasses. A battery with wires to a box of water, crossed out. An open box with two strips, and a flame beside it, crossed out. "
            "A meter that shows V, with an A crossed out. A battery with a resistor between its poles. A button cell and a flat pack, crossed out. A person in a loop of wire, crossed out. "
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
    person(c, x - 0.45, y + 0.3, 1.2)
    c.polygon([(x - 1.3, y - 0.42), (x + 1.3, y - 0.42), (x + 1.3, y - 0.26), (x - 1.3, y - 0.26)], fill="#E3D5C0", color=EDGE, width=1.2)
    c.polygon([(x - 1.12, y - 0.95), (x + 1.12, y - 0.95), (x + 1.12, y - 0.42), (x - 1.12, y - 0.42)], fill="white", color=None)
    for s in (-1, 1):
        c.segment((x + s * 1.1, y - 0.42), (x + s * 1.1, y - 0.95), color=EDGE, width=2.0)
    box(c, x + 0.65, y - 0.26, 0.85, 0.45)

    x, y = mid[2]
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.62 - 0.5, y - 0.38, x + s * 0.62 + 0.5, y + 0.37, 0.25, fill=tint("#5B8DB8", 0.85), color=EDGE, width=1.5)
        c.path([(x + s * 1.12, y + 0.12), (x + s * 1.45, y + 0.27)], color=EDGE, width=1.5)
    c.segment((x - 0.12, y + 0.05), (x + 0.12, y + 0.05), color=EDGE, width=1.5)

    x, y = mid[3]
    box(c, x, y - 0.72, 1.0, 0.6)
    battery(c, x, y + 0.45, 0.9)
    c.path([(x - 0.45, y + 0.45), (x - 0.66, y + 0.45), (x - 0.66, y + 0.05), (x - 0.3, y + 0.05)], color=EDGE, width=1.1)
    c.path([(x + 0.55, y + 0.45), (x + 0.66, y + 0.45), (x + 0.66, y + 0.05), (x + 0.3, y + 0.05)], color=EDGE, width=1.1)
    no(c, x, y)

    x, y = mid[4]
    box(c, x - 0.75, y - 0.7, 1.15, 0.8)
    for k, ink in ((0.7, "#E8833A"), (0.4, "#F7D774")):
        left = [(x + 0.75 - 0.42 * k * math.sin(math.pi * u ** 0.6), y - 0.5 + 1.3 * k * u) for u in [i / 24 for i in range(25)]]
        c.polygon(left + [(2 * (x + 0.75) - a, b) for a, b in reversed(left)], fill=ink, color=None)
    no(c, x + 0.75, y - 0.08, 0.68)

    x, y = mid[5]
    c.circle((x - 0.6, y), 0.55, fill="white", color=EDGE, width=1.6)
    c.text((x - 0.6, y), "V", gap=0)
    c.text((x + 0.75, y), "A", gap=0)
    no(c, x + 0.75, y, 0.45)

    x, y = mid[6]
    battery(c, x, y - 0.4, 1.3, 0.5)
    c.path([(x - 0.65, y - 0.4), (x - 0.95, y - 0.4), (x - 0.95, y + 0.5), (x - 0.4, y + 0.5)], color=EDGE, width=1.3)
    c.path([(x + 0.75, y - 0.4), (x + 0.95, y - 0.4), (x + 0.95, y + 0.5), (x + 0.4, y + 0.5)], color=EDGE, width=1.3)
    c.rounded_rect(x - 0.42, y + 0.35, x + 0.42, y + 0.65, 0.1, fill="#E9D8B4", color=EDGE, width=1.1)
    for dx, ink in ((-0.2, "#8A4B2A"), (0.0, "#222222"), (0.2, "#8A4B2A")):
        c.segment((x + dx, y + 0.36), (x + dx, y + 0.64), color=ink, width=1.8)

    x, y = mid[7]
    c.rounded_rect(x - 0.62, y - 0.55, x + 0.08, y + 0.6, 0.08, fill="#4B5563", color=EDGE, width=1.0)
    c.circle((x + 0.42, y - 0.1), 0.27, n=36, fill="#D5D9DE", color=EDGE, width=1.2)
    c.circle((x + 0.42, y - 0.1), 0.18, n=36, color=EDGE, width=0.8)
    no(c, x, y)

    x, y = mid[8]
    person(c, x, y + 0.12, 0.95)
    c.path([(x - 0.18, y + 0.08), (x - 0.72, y + 0.08), (x - 0.62, y - 0.72), (x + 0.62, y - 0.72), (x + 0.72, y + 0.08), (x + 0.18, y + 0.08)], color=COPPER, width=1.6)
    no(c, x, y)

    x, y = mid[9]
    c.polygon([(x - 1.2, y - 0.8), (x + 1.2, y - 0.8), (x + 1.2, y + 0.95), (x - 1.2, y + 0.95)], fill="white", color=EDGE, width=1.2)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        c.text((x, y + dy), r"\strut " + word, size="small", gap=0)
        c.segment((x - 0.7, y + dy - 0.42), (x + 0.7, y + dy - 0.42), color="ink", width=0.9)
    c.view(0, 16, 0.45, 7.6)
