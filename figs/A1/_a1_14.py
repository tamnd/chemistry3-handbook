"""Shared by the figures of A1, Chapter 14: a control chart with its middle and its limits, a rack of small bottles, a card, a letter, a thermometer,
and the two data sets of the chapter.

The canvas is in centimetres (_a1.page).
"""

import csv
import math
from pathlib import Path
from statistics import mean, stdev

from _a1_03 import (ANALYTE, GREY, INDICATOR, METAL, PAPER, PRODUCT, RIGHT, RIM, SMALL, STRUT, TITRANT, W, WRONG, balance, bottle, cross, drop, flask, hook, page,
                    paper, strip, tablet, tint, tube)

DATA = Path(__file__).resolve().parents[2] / "data" / "A1"
LIMIT = WRONG                                # the two limits of a chart and each point outside


def words(c, at, text, pos="center", colour="ink", **kw):
    """Words on one line with the same height as all others."""
    c.text(at, text if text.startswith("$") else STRUT + text, pos=pos, color=colour, **kw)


def lines(c, x, y, rows, step=0.45, pos="center", colour="ink", **kw):
    """Some lines of words, the first at the height y."""
    for k, t in enumerate(rows):
        words(c, (x, y - step * k), t, pos=pos, colour=colour, **kw)


class Chart:
    """A control chart in the box (x0, y0, x1, y1). The middle is mid and one standard deviation is s. The height shows `reach` standard deviations on each side.
    n is the number of days on the width."""

    def __init__(self, c, box, n, mid=0.0, s=1.0, reach=4.2, warn=True, frame=True, end=None):
        self.c, self.box, self.n, self.mid, self.s, self.reach = c, box, n, mid, s, reach
        x0, y0, x1, y1 = box
        if frame:
            c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="#FBFCFD", color="light", width=0.6)
        for k in (-3, -2, 0, 2, 3):
            if abs(k) == 2 and not warn:
                continue
            y = self.y(mid + k * s)
            c.segment((x0, y), (x1, y), color=LIMIT if abs(k) == 3 else "ink" if k == 0 else GREY, width=1.2 if abs(k) == 3 else 0.9 if k == 0 else 0.6,
                      dash="dotted" if abs(k) == 2 else "solid")

    def x(self, day):
        return self.box[0] + (self.box[2] - self.box[0]) * (day - 0.4) / (self.n + 0.2)

    def y(self, v):
        return (self.box[1] + self.box[3]) / 2 + (v - self.mid) / self.s * (self.box[3] - self.box[1]) / 2 / self.reach

    def points(self, values, first=1, r=0.075, colour=ANALYTE, join=True, mark=True):
        """The values of the days from `first` on. A point outside the limits is red and has a ring."""
        at = [(self.x(first + k), self.y(v)) for k, v in enumerate(values)]
        if join:
            self.c.path(at, color="#A9B8D8", width=0.7)
        for p, v in zip(at, values, strict=True):
            out = mark and abs(v - self.mid) > 3 * self.s
            self.c.circle(p, r, n=18, fill=LIMIT if out else colour, color=None)
            if out:
                self.c.circle(p, 2.1 * r, n=30, color=LIMIT, width=1.1)
        return at


def vial(c, x, y, h=0.8, fill="#F6C98A", colour=RIM):
    """A small closed bottle with its foot at y."""
    w = 0.5 * h
    c.rounded_rect(x - w / 2, y, x + w / 2, y + 0.72 * h, 0.06 * h, fill="white", color=colour, width=0.8)
    c.polygon([(x - w / 2 + 0.03, y + 0.03), (x + w / 2 - 0.03, y + 0.03), (x + w / 2 - 0.03, y + 0.5 * h), (x - w / 2 + 0.03, y + 0.5 * h)], fill=fill, color=None)
    c.polygon([(x - 0.3 * w, y + 0.72 * h), (x + 0.3 * w, y + 0.72 * h), (x + 0.3 * w, y + 0.95 * h), (x - 0.3 * w, y + 0.95 * h)], fill="#4B5563", color="#374151", width=0.5)
    return y + 0.95 * h


def card(c, x0, y0, x1, y1, colour=GREY, strong=False):
    """A field with round corners."""
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=colour, width=1.3 if strong else 0.8, fill=tint(colour, 0.86 if strong else 0.94))


def letter(c, x, y, w, h, rows, head="", step=0.45, colour="muted"):
    """A sheet with a folded corner, a head in bold and some lines."""
    paper(c, x, y, w, h, colour=colour)
    top = y + h - 0.42
    if head:
        words(c, (x + 0.2, top), r"\textbf{" + head + "}", pos="right")
        top -= step * 1.15
    lines(c, x + 0.2, top, rows, step=step, pos="right")


def thermometer(c, x, y, h=1.7, part=0.4, colour=WRONG):
    """A thermometer with its bulb at the foot y."""
    c.rounded_rect(x - 0.09, y + 0.2, x + 0.09, y + h, 0.085, fill="white", color=RIM, width=0.9)
    c.circle((x, y + 0.17), 0.17, n=30, fill=colour, color=RIM, width=0.9)
    c.segment((x, y + 0.2), (x, y + 0.32 + part * (h - 0.5)), color=colour, width=2.4)
    for k in range(5):
        c.segment((x + 0.09, y + 0.5 + k * (h - 0.7) / 4), (x + 0.2, y + 0.5 + k * (h - 0.7) / 4), color="ink", width=0.5)


def pill(c, x, y, text, colour, w=1.9, h=0.5):
    """A word in a small coloured field."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.2, fill=tint(colour, 0.85), color=colour, width=1.0)
    words(c, (x, y), text, colour=colour)


def bell(z, s=1.0):
    return math.exp(-z * z / 2 / s / s) / math.sqrt(2 * math.pi) / s


def kilogram():
    """The 217 values as pairs (year, value in mg minus the mean of the years to 1984), and the standard deviation of those years."""
    with open(DATA / "mass-check-1975" / "extract" / "values.csv") as f:
        rows = [(float(r["year"]), float(r["value_mg"])) for r in csv.DictReader(f)]
    old = [v for t, v in rows if t < 1985]
    mid = sum(old) / len(old)
    s = math.sqrt(sum((v - mid) ** 2 for v in old) / (len(old) - 1))
    if len(rows) != 217 or len(old) != 99 or round(s, 4) != 0.0307:
        raise ValueError("the file of the kilogram has changed")
    return [(t, v - mid) for t, v in rows], s


def serum():
    """The nine laboratories of round robin 38 as {letters: {column: text}}."""
    with open(DATA / "rr38" / "extract" / "results.csv") as f:
        return {r["lab"]: r for r in csv.DictReader(f)}


NEW_BOTTLE = (50.2, 49.7, 50.4, 49.9, 50.1, 49.5, 50.3, 49.8, 50.0, 50.5, 49.6, 50.0, 51.2, 50.8, 51.5, 50.9, 51.0, 51.6, 50.7, 51.3, 51.1, 50.6, 51.4, 51.1)


def new_bottle_chart(c, y0=1.15, y1=5.0):
    """The chart of the control sample of chloride with its scale. The limits come from the first ten days."""
    mid, s = mean(NEW_BOTTLE[:10]), stdev(NEW_BOTTLE[:10])
    g = Chart(c, (1.3, y0, 13.2, y1), 24, mid=mid, s=s, reach=5.8)
    for v in (mid + 3 * s, mid, mid - 3 * s):
        words(c, (1.15, g.y(v)), f"{v:.1f}", pos="left", colour="ink" if v == mid else LIMIT)
    for day in (1, 6, 12, 18, 24):
        words(c, (g.x(day), y0 - 0.35), str(day))
    words(c, (1.3, y1 + 0.3), "mg/L", pos="right", colour="mutedtext")
    words(c, (13.2, y0 - 0.8), "day", pos="left", colour="mutedtext")
    return g


__all__ = ["ANALYTE", "Chart", "GREY", "INDICATOR", "LIMIT", "METAL", "NEW_BOTTLE", "PAPER", "PRODUCT", "RIGHT", "RIM", "SMALL", "STRUT", "TITRANT", "W", "WRONG", "balance", "bell",
           "bottle", "card", "cross", "drop", "flask", "hook", "kilogram", "letter", "lines", "new_bottle_chart", "page", "paper", "pill", "serum", "strip", "tablet", "thermometer", "tint",
           "tube", "vial", "words"]
