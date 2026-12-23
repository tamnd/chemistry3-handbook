"""Shared by the figures of A1, Chapter 12: the line of an electrode, the plot of Gran, the measured numbers of Bower and Bates (1955) and
of the certificate of SRM 186g, and the things on the table: beaker, stick, wire, reference, bottle and meter.

A plus ion is orange and has a plus on it, a minus ion is blue and has a minus on it, so that a figure reads in grey too.
"""

import csv
import math
from pathlib import Path

from _a1 import ANALYTE, GREY, PRODUCT, RIGHT, STRUT, TITRANT, WRONG, page, tint
from _a1_numbers import PKA, davies

W = 13.46                                # the width of a page across the text, in centimetres
PLUS, MINUS, WATER = TITRANT, ANALYTE, "#A9CDE6"
S = 59.16                                # mV for one unit of pH at 25 °C, as the chapter prints it
SEA = "#2F7FB5"                          # the potassium chloride of a reference
SILVER, COAT = "#C3C9D2", "#6E5A7E"      # silver, and silver chloride that has seen the light
BUFFERS = Path("data/A1/clark-lubs-1955/extract/buffers.csv")
CERTIFICATE = Path("data/A1/srm-186g/extract/ph.csv")


def slope(t):
    """The slope of a perfect electrode in mV at t degrees Celsius."""
    return 0.19842 * (t + 273.15)


def borate():
    """The titration of boric acid of 1955 as pairs of mL and pH: Bower and Bates, Table 5."""
    with open(BUFFERS, newline="", encoding="utf-8") as f:
        return [(float(r["x_mL"]), float(r["pH"])) for r in csv.DictReader(f) if r["table"] == "5"]


def phosphate(mixture="equimolal"):
    """The certified pH of a phosphate buffer as pairs of degrees and pH."""
    with open(CERTIFICATE, newline="", encoding="utf-8") as f:
        return [(float(r["t_C"]), float(r["pH"])) for r in csv.DictReader(f) if r["mixture"] == mixture]


def gran(points):
    """The mL times ten to minus the pH for each pair of mL and pH."""
    return [(v, v * 10 ** -p) for v, p in points]


def ruler(points):
    """The best line through pairs of x and y: where it meets the axis, and its steepness."""
    n = len(points)
    mx, my = sum(x for x, _ in points) / n, sum(y for _, y in points) / n
    b = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    return mx - my / b, b


def ion(c, x, y, z, r=0.2, faint=False, width=0.8, ink=None):
    """An ion with its charge drawn as strokes: z = 1, 2 or -1, -2."""
    ink = ink or (PLUS if z > 0 else MINUS)
    c.circle((x, y), r, n=28, fill=tint(ink, 0.82 if not faint else 0.94), color=ink, width=width)
    n, a = abs(z), {1: 0.5, 2: 0.28}[abs(z)] * r
    for k in range(n):
        u = x + (k - (n - 1) / 2) * {1: 0, 2: 0.74}[n] * r
        c.segment((u - a, y), (u + a, y), color=ink, width=1.1 if r > 0.12 else 0.8)
        if z > 0:
            c.segment((u, y - a), (u, y + a), color=ink, width=1.1 if r > 0.12 else 0.8)


def dot(c, x, y, colour="ink", r=0.09):
    """A measured value."""
    c.circle((x, y), r, n=18, fill=colour, color="white", width=0.5)


def ring(c, x, y, colour="ink", r=0.09):
    """A value that is not used."""
    c.circle((x, y), r, n=18, fill="white", color=colour, width=0.9)


def panel(c, x0, y0, x1, y1, colour="light", fill=None):
    """A frame for one part of a figure."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=colour, width=0.8, closed=True, layer=0, **({"fill": fill} if fill else {}))


def box(c, x0, y0, x1, y1, colour="ink", light=0.9, r=0.15, width=1.0):
    """A box with round corners in a light tint of its colour."""
    c.rounded_rect(x0, y0, x1, y1, r, color=colour, width=width, fill="#F3F4F6" if colour == "ink" else tint(colour, light))


def beaker(c, x, y, w, h, full=0.7, colour=SEA):
    """A beaker with its floor in the middle at (x, y), filled to the part `full` of its height."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + full * h), (x - w / 2, y + full * h)], fill=tint(colour, 0.84), color=None)
    c.segment((x - w / 2, y + full * h), (x + w / 2, y + full * h), color=colour, width=0.8)
    c.path([(x - w / 2 - 0.1, y + h + 0.05), (x - w / 2, y + h - 0.05), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h - 0.05),
            (x + w / 2 + 0.1, y + h + 0.05)], color="ink", width=1.4)


def meter(c, x, y, words, w=2.1, h=0.85, colour="ink"):
    """A meter with its middle at (x, y) and the number on its window."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color="ink", width=1.1, fill="#E5E7EB")
    c.rounded_rect(x - w / 2 + 0.14, y - h / 2 + 0.13, x + w / 2 - 0.14, y + h / 2 - 0.13, 0.05, color=GREY, width=0.6, fill="white")
    c.text((x, y), STRUT + words, color=colour)


def probe(c, x, top, low, r=0.14):
    """The stick of a pH meter from the height top down to low, with its ball of glass."""
    c.rounded_rect(x - r, low + r, x + r, top, 0.08, color="ink", width=0.9, fill="#F3F4F6")
    c.circle((x, low + r), 1.15 * r, n=28, fill="#CBD5E1", color="ink", width=0.9)


def wire(c, x, top, low, coat=None, w=0.09):
    """A silver wire from top to low; from the height coat down it has a coat of silver chloride."""
    c.polygon([(x - w / 2, low), (x + w / 2, low), (x + w / 2, top), (x - w / 2, top)], fill=SILVER, color="ink", width=0.7)
    if coat is not None:
        c.rounded_rect(x - w, low - 0.05, x + w, coat, 0.06, fill=COAT, color="ink", width=0.7)


def reference(c, x, top, low, w=0.5, full=0.75):
    """A reference electrode: a tube with its own sea, a wire with its coat, and a plug at the bottom."""
    h = top - low
    c.polygon([(x - w / 2, low), (x + w / 2, low), (x + w / 2, low + full * h), (x - w / 2, low + full * h)], fill=tint(SEA, 0.62), color=None)
    c.path([(x - w / 2, top), (x - w / 2, low), (x + w / 2, low), (x + w / 2, top)], color="ink", width=1.1)
    c.polygon([(x - 0.1, low - 0.06), (x + 0.1, low - 0.06), (x + 0.1, low + 0.14), (x - 0.1, low + 0.14)], fill="#E7D9BE", color="ink", width=0.7)
    wire(c, x, top + 0.12, low + 0.28 * h, low + 0.55 * h)


def bottle(c, x, y, words, w=0.95, h=1.35, colour=RIGHT):
    """A small bottle of buffer with its floor in the middle at (x, y) and its pH on the label."""
    c.rounded_rect(x - w / 2, y, x + w / 2, y + 0.74 * h, 0.1, color="ink", width=1.0, fill=tint(colour, 0.75))
    c.rounded_rect(x - 0.24 * w, y + 0.74 * h, x + 0.24 * w, y + h, 0.05, color="ink", width=1.0, fill="#4B5563")
    c.polygon([(x - w / 2, y + 0.16 * h), (x + w / 2, y + 0.16 * h), (x + w / 2, y + 0.55 * h), (x - w / 2, y + 0.55 * h)], fill="white", color="ink", width=0.6)
    c.text((x, y + 0.355 * h), words, size="footnotesize")


def note(c, x, y, words, to=None, pos="right", colour="ink"):
    """Words with a thin line from them to the thing they name."""
    c.text((x, y), STRUT + words, pos=pos, gap=0, color=colour)
    if to is not None:
        c.segment((x - 0.1, y) if pos == "right" else (x + 0.1, y) if pos == "left" else (x, y), to, color=GREY, width=0.6)


__all__ = ["ANALYTE", "COAT", "GREY", "MINUS", "PKA", "PLUS", "PRODUCT", "RIGHT", "S", "SEA", "SILVER", "STRUT", "TITRANT", "W", "WATER", "WRONG",
           "beaker", "borate", "bottle", "box", "davies", "dot", "gran", "ion", "math", "meter", "note", "page", "panel", "phosphate", "probe",
           "reference", "ring", "ruler", "slope", "tint", "wire"]
