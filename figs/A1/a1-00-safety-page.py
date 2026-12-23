"""A1, The kit and the rules, fig:a1-safety-page. Eight rules of the home labs as small pictures."""

import math

from _a1_00 import tint

from chb.figlib import FULL, figure

COLOURS = "real"
RED, EDGE, SKIN, CLOTH = "#B3261E", "#5A6470", "#F1D3B8", tint("#5B8DB8", 0.6)
WORDS = [("no small child,", "no pet"), ("an adult", "at the table"), ("glasses on, when", "the box says so"), ("the lid of the", "battery stays shut"),
         ("open cups,", "with a label"), ("nothing is eaten,", "nothing is tasted"), ("no cleaning", "product"), ("two numbers", "on the wall")]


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


def cup(c, x, y, w, h, full=0.55, fill="#BFD9EC"):
    c.polygon([(x - 0.36 * w, y), (x + 0.36 * w, y), (x + (0.36 + 0.14 * full) * w, y + full * h), (x - (0.36 + 0.14 * full) * w, y + full * h)], fill=fill, color=None)
    c.path([(x - w / 2, y + h), (x - 0.36 * w, y), (x + 0.36 * w, y), (x + w / 2, y + h)], color=EDGE, width=1.4)


@figure("a1-00-safety-page", size=(FULL, 2.9), kind="drawing",
        alt="Eight small pictures. A small child, crossed out. A large person behind a table with a cup. Safety glasses. A pocket scale from below, with a screw on the lid of its battery. Two open cups with labels. A spoon and a mouth, "
            "crossed out. A bottle of a cleaning product, crossed out. A sheet with a line for the poison centre and a line for the emergency number.")
def eight(c):
    at = [(2.1 + 3.55 * (i % 4), 5.4 - 3.7 * (i // 4)) for i in range(8)]
    for (x, y), (a, b) in zip(at, WORDS, strict=True):
        c.text((x, y - 0.55), r"\strut " + a, size="small", gap=0)
        c.text((x, y - 0.98), r"\strut " + b, size="small", gap=0)
    mid = [(x, y + 0.9) for x, y in at]

    x, y = mid[0]
    person(c, x, y)
    no(c, x, y)

    x, y = mid[1]
    person(c, x - 0.35, y + 0.3, 1.2)
    c.polygon([(x - 1.3, y - 0.42), (x + 1.3, y - 0.42), (x + 1.3, y - 0.26), (x - 1.3, y - 0.26)], fill="#E3D5C0", color=EDGE, width=1.2)
    c.polygon([(x - 1.12, y - 0.95), (x + 1.12, y - 0.95), (x + 1.12, y - 0.42), (x - 1.12, y - 0.42)], fill="white", color=None)
    for s in (-1, 1):
        c.segment((x + s * 1.1, y - 0.42), (x + s * 1.1, y - 0.95), color=EDGE, width=2.0)
    cup(c, x + 0.75, y - 0.26, 0.5, 0.55)

    x, y = mid[2]
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.62 - 0.5, y - 0.38, x + s * 0.62 + 0.5, y + 0.37, 0.25, fill=tint("#5B8DB8", 0.85), color=EDGE, width=1.5)
        c.path([(x + s * 1.12, y + 0.12), (x + s * 1.45, y + 0.27)], color=EDGE, width=1.5)
    c.segment((x - 0.12, y + 0.05), (x + 0.12, y + 0.05), color=EDGE, width=1.5)

    x, y = mid[3]
    c.rounded_rect(x - 1.15, y - 0.75, x + 1.15, y + 0.75, 0.16, fill="#D5D9DE", color=EDGE, width=1.4)
    for a in (-0.95, 0.95):
        for b in (-0.55, 0.55):
            c.circle((x + a, y + b), 0.08, n=16, fill="#4B5563", color=None)
    c.rounded_rect(x - 0.55, y - 0.4, x + 0.55, y + 0.4, 0.1, fill="#EEF0F2", color=EDGE, width=1.4)
    c.circle((x + 0.34, y), 0.13, n=24, fill="white", color=EDGE, width=1.2)
    c.segment((x + 0.26, y - 0.07), (x + 0.42, y + 0.07), color=EDGE, width=1.2)

    x, y = mid[4]
    for s, t in ((-1, "A"), (1, "B")):
        cup(c, x + s * 0.68, y - 0.7, 1.05, 1.35, 0.5, "#BFD9EC" if s < 0 else "#E4C6DE")
        c.rounded_rect(x + s * 0.68 - 0.24, y - 0.4, x + s * 0.68 + 0.24, y + 0.06, 0.04, fill="white", color=EDGE, width=0.8)
        c.text((x + s * 0.68, y - 0.17), t, size="small", gap=0)

    x, y = mid[5]
    c.polygon([(x - 0.72 + 0.27 * math.cos(math.radians(a)), y + 0.36 * math.sin(math.radians(a))) for a in range(0, 360, 12)], fill="white", color=EDGE, width=1.3)
    c.path([(x - 0.45, y), (x + 0.75, y)], color=EDGE, width=2.6)
    c.polygon([(x - 0.72 + 0.17 * math.cos(math.radians(a)), y + 0.05 + 0.2 * math.sin(math.radians(a))) for a in range(0, 360, 12)], fill="#F6F3E6", color=EDGE, width=0.6)
    no(c, x, y)

    x, y = mid[6]
    c.polygon([(x + a, y - 0.75 + b) for a, b in ((-0.42, 0), (0.42, 0), (0.42, 0.98), (0.16, 1.2), (0.16, 1.5), (-0.16, 1.5), (-0.16, 1.2), (-0.42, 0.98))], fill="white", color=EDGE, width=1.2)
    for dy in (-0.48, -0.28, -0.08):
        c.segment((x - 0.24, y + dy), (x + 0.24, y + dy), color=EDGE, width=0.8)
    no(c, x, y)

    x, y = mid[7]
    c.polygon([(x - 1.15, y - 0.8), (x + 1.15, y - 0.8), (x + 1.15, y + 0.95), (x - 1.15, y + 0.95)], fill="white", color=EDGE, width=1.2)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        c.text((x, y + dy), r"\strut " + word, size="small", gap=0)
        c.segment((x - 0.7, y + dy - 0.42), (x + 0.7, y + dy - 0.42), color="ink", width=0.9)
    c.view(0, 15, 0.45, 7.6)
