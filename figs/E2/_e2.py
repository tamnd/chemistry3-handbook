"""Shared by the figures of E2: the page in centimetres, the four boxes with their colours and their signs, and the arrows of
a source and of a sink.

Each box of nature has one colour and one sign in the whole volume: air a cloud, water a wave, soil a hatch, living things a
leaf. The sign repeats the colour, so that a figure reads in grey too. A source is an arrow with a full head, a sink an
arrow with an open head.
"""

import math

from chb.figlib import tint

AIR, WATER, SOIL, LIFE = "#4F6D8F", "#0369A1", "#92400E", "#4D7C0F"
NATURE = {"air": AIR, "water": WATER, "soil": SOIL, "life": LIFE}
STUFF = "#BE123C"                        # the substance that the figure follows
MEASURED, COMPUTED, INVENTED = "#1F2328", "#0F6868", "#6B7280"          # filled dots, a line, open rings
GREY = "#6B7280"
STRUT = r"\strut "                       # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def sign(c, what, x, y, r=0.28, colour=None):
    """The sign of a box of nature with its middle at (x, y), inside a circle of the radius r."""
    ink = colour or NATURE[what]
    if what == "air":
        puffs = ((-0.52, -0.12, 0.34), (-0.1, 0.22, 0.46), (0.46, -0.02, 0.4))
        for k in (0, 1):                 # first the dark ground, then the light inside, so that one outline is left
            for a, b, s in puffs:
                c.circle((x + a * r, y + b * r), s * r - 0.022 * k, color=ink if k == 0 else tint(ink, 0.8), fill=ink if k == 0 else tint(ink, 0.8), width=0.3)
            low, high = y - 0.46 * r + 0.022 * k, y
            c.polygon([(x - 0.52 * r, low), (x + 0.46 * r, low), (x + 0.46 * r, high), (x - 0.52 * r, high)],
                      color=ink if k == 0 else tint(ink, 0.8), fill=ink if k == 0 else tint(ink, 0.8), width=0.3)
    elif what == "water":
        for d in (0.38, -0.1, -0.58):
            c.path([(x + r * (t / 12 - 1), y + r * (d + 0.17 * math.sin(math.pi * t / 6))) for t in range(25)], color=ink, width=1.3)
    elif what == "soil":
        c.segment((x - r, y + 0.45 * r), (x + r, y + 0.45 * r), color=ink, width=1.3)
        for k in range(5):
            a = x + r * (-0.6 + 0.4 * k)
            c.segment((a, y + 0.4 * r), (a - 0.4 * r, y - 0.55 * r), color=ink, width=0.9)
    elif what == "life":
        half = [(t / 12, 0.42 * math.sin(math.pi * t / 12)) for t in range(13)]
        turn = lambda u, v: (x + r * (0.7 * (2 * u - 1) - 0.7 * v), y + r * (0.7 * (2 * u - 1) + 0.7 * v))
        c.polygon([turn(u, v) for u, v in half] + [turn(u, -v) for u, v in reversed(half)], color=ink, fill=tint(ink, 0.7), width=1.1)
        c.segment(turn(-0.18, 0), turn(0.82, 0), color=ink, width=0.9)
    else:
        raise ValueError(f"no box of nature has the name {what}")


def way(c, p, q, words="", source=True, colour=STUFF, width=1.6, head=0.24, at=0.5, pos=90):
    """The arrow of a source, with a full head, or of a sink, with an open head, from p to q. words stand beside it on the
    side pos, in degrees."""
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    base = (q[0] - head * u[0], q[1] - head * u[1])
    wing = 0.42 * head
    c.segment(p, base, color=colour, width=width)
    c.polygon([q, (base[0] - wing * u[1], base[1] + wing * u[0]), (base[0] + wing * u[1], base[1] - wing * u[0])],
              color=colour, fill=colour if source else "white", width=1.0)
    if words:
        c.text((p[0] + at * (q[0] - p[0]), p[1] + at * (q[1] - p[1])), STRUT + words, pos=pos, color=colour, gap=3)


def store(c, x0, y0, x1, y1, what, name="", level=None, r=0.14):
    """A box of nature from (x0, y0) to (x1, y1), with its sign in the upper left corner and its name beside the sign. level is
    the share of the box that the substance fills, from 0 to 1, drawn from the ground up. Gives the middle of the box."""
    ink = NATURE[what]
    c.rounded_rect(x0, y0, x1, y1, r, color=ink, width=1.4, fill=tint(ink, 0.92))
    if level:
        top = y0 + 0.05 + level * (y1 - y0 - 0.1)
        c.polygon([(x0 + 0.05, y0 + 0.05), (x1 - 0.05, y0 + 0.05), (x1 - 0.05, top), (x0 + 0.05, top)], color=tint(STUFF, 0.7), fill=tint(STUFF, 0.8), width=0.3)
        c.segment((x0 + 0.05, top), (x1 - 0.05, top), color=STUFF, width=1.2)
    sign(c, what, x0 + 0.42, y1 - 0.38)
    if name:
        c.text((x0 + 0.8, y1 - 0.38), STRUT + name, pos=0, color=ink, gap=0)
    return (x0 + x1) / 2, (y0 + y1) / 2


__all__ = ["AIR", "COMPUTED", "GREY", "INVENTED", "LIFE", "MEASURED", "NATURE", "SOIL", "STRUT", "STUFF", "WATER", "page", "sign",
           "store", "tint", "way"]
