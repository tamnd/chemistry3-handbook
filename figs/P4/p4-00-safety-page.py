"""P4, The kit and the rules, fig:p4-safety-page. The rules of the home labs in ten small pictures."""

import math

from _p4_00 import tint

from chb.figlib import FULL, figure

COLOURS = "real"
RED, EDGE, SKIN, CLOTH, GLASS = "#B3261E", "#5A6470", "#F1D3B8", tint("#5B8DB8", 0.6), "#BFD9EC"
WORDS = [("no small child,", "no animal"), ("an adult", "at the table"), ("glasses on, when", "the box says so"), ("the battery lid", "stays shut"), ("open cups, never", "a closed bottle"),
         ("nobody eats", "or drinks"), ("no cleaner", "near the cups"), ("no flame,", "no smoking"), ("45 °C at most,", "no kettle"), ("two numbers", "on the wall")]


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


def cup(c, x, y, w, h, full=0.55, bubbles=False):
    c.polygon([(x - 0.36 * w, y), (x + 0.36 * w, y), (x + (0.36 + 0.14 * full) * w, y + full * h), (x - (0.36 + 0.14 * full) * w, y + full * h)], fill=GLASS, color=None)
    c.path([(x - w / 2, y + h), (x - 0.36 * w, y), (x + 0.36 * w, y), (x + w / 2, y + h)], color=EDGE, width=1.4)
    if bubbles:
        for u, v in ((-0.2, 0.12), (0.05, 0.3), (0.2, 0.18), (-0.1, 0.45), (0.12, 0.7), (-0.14, 0.86)):
            c.circle((x + u * w, y + v * h), 0.05, n=16, fill="white", color=EDGE, width=0.7)


@figure("p4-00-safety-page", size=(FULL, 2.75), kind="drawing",
        alt="Ten small pictures. A small child, crossed out. A large person behind a table with a cup. Safety glasses. A pocket scale from below, with a screw on the lid of its battery. An open cup with bubbles, and beside it a closed bottle, "
            "crossed out. A cup and a tablet, crossed out. A bottle of a cleaning product, crossed out. A flame, crossed out. A thermometer in a cup with a mark at 45 degrees. A sheet with a line for the poison centre and one for the emergency number.")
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
    cup(c, x - 0.75, y - 0.7, 1.0, 1.35, 0.5, bubbles=True)
    c.polygon([(x + 0.68 + a, y - 0.7 + b) for a, b in ((-0.3, 0), (0.3, 0), (0.3, 0.85), (0.13, 1.08), (0.13, 1.2), (-0.13, 1.2), (-0.13, 1.08), (-0.3, 0.85))], fill=GLASS, color=EDGE, width=1.1)
    c.polygon([(x + 0.5, y + 0.5), (x + 0.86, y + 0.5), (x + 0.86, y + 0.7), (x + 0.5, y + 0.7)], fill=EDGE, color=EDGE, width=0.8)
    no(c, x + 0.68, y - 0.05, 0.82)

    x, y = mid[5]
    cup(c, x - 0.32, y - 0.52, 0.75, 1.0)
    c.rounded_rect(x + 0.22, y - 0.5, x + 0.78, y - 0.3, 0.06, fill="#F2C879", color=EDGE, width=1.0)
    no(c, x, y)

    x, y = mid[6]
    c.polygon([(x + a, y - 0.75 + b) for a, b in ((-0.42, 0), (0.42, 0), (0.42, 0.98), (0.16, 1.2), (0.16, 1.5), (-0.16, 1.5), (-0.16, 1.2), (-0.42, 0.98))], fill="white", color=EDGE, width=1.2)
    for dy in (-0.48, -0.28, -0.08):
        c.segment((x - 0.24, y + dy), (x + 0.24, y + dy), color=EDGE, width=0.8)
    no(c, x, y)

    x, y = mid[7]
    for k, ink in ((1.0, "#E8833A"), (0.55, "#F7D774")):
        left = [(x - 0.42 * k * math.sin(math.pi * u ** 0.6), y - 0.62 + 1.3 * k * u) for u in [i / 24 for i in range(25)]]
        c.polygon(left + [(2 * x - a, b) for a, b in reversed(left)], fill=ink, color=None)
    no(c, x, y)

    x, y = mid[8]
    cup(c, x - 0.15, y - 0.75, 1.15, 1.2, 0.6)
    c.rounded_rect(x - 0.02, y - 0.6, x + 0.16, y + 0.95, 0.08, fill="white", color=EDGE, width=1.0)
    c.segment((x + 0.07, y - 0.5), (x + 0.07, y + 0.4), color=RED, width=2.4)
    c.segment((x + 0.16, y + 0.6), (x + 0.42, y + 0.6), color=EDGE, width=1.0)
    c.text((x + 0.5, y + 0.6), "45", pos="right", size="small", gap=0)

    x, y = mid[9]
    c.polygon([(x - 1.2, y - 0.8), (x + 1.2, y - 0.8), (x + 1.2, y + 0.95), (x - 1.2, y + 0.95)], fill="white", color=EDGE, width=1.2)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        c.text((x, y + dy), r"\strut " + word, size="small", gap=0)
        c.segment((x - 0.7, y + dy - 0.42), (x + 0.7, y + dy - 0.42), color="ink", width=0.9)
    c.view(0, 16, 0.45, 7.6)
