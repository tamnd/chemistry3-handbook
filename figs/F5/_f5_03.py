"""Shared by the figures of F5, Chapter 3: a sheet of a file, a plot in centimetres, the runs of the enzyme and a packed line.

The drawings read the raw files of data/F5 themselves, and `unpack` is a reader in Python. So a picture and a listing in Go
are two ways to the same numbers.
"""

import functools
import os
import re

from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint
from _f5_01 import FINE, PAPER, PITCH, card, code, cross, lines, row, strip, tick, tt

from chb.figlib import FILL

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SMALL_STEP = 1 / 120                                       # half a second, in minutes
SHORT = "A02K5J2%j1TL"
LONG = "@VKT%TLkj%J%KLJ%njKjL%kL%jJULJ%kLK1%lLMNPNPRLJ0QTOJ1P"
KINDS = (("@ABCDEFGHI", "abcdefghi", "value"), ("%JKLMNOPQR", "jklmnopqr", "step"))


def text_of(*path):
    with open(os.path.join(ROOT, *path), encoding="utf-8") as f:
        return f.read().splitlines()


@functools.cache
def run(name):
    """A run of the enzyme: the times in seconds, the readings, and how many times had a second point."""
    times, readings, mended = [], [], 0
    for line in text_of("data", "F5", "frere-raw", "raw", name + ".csv"):
        time, _, reading = line.partition(";")
        if not re.fullmatch(r"\d+(\.\d+)+", time) or not reading.strip(";"):
            continue
        if time.count(".") == 2:
            a, b, c = time.split(".")
            time, mended = f"{a}.{b}{c}", mended + 1
        times.append(60 * float(time))
        readings.append(float(reading.rstrip(";")))
    return times, readings, mended


def pieces(packed):
    """The pieces of a packed line, as (text, kind, number)."""
    out = []
    for text in re.findall(r"\D\d*", packed):
        head, rest = text[0], text[1:]
        for plus, minus, kind in KINDS:
            if head in plus:
                out.append((text, kind, int(str(plus.index(head)) + rest)))
            elif head in minus:
                out.append((text, kind, -int(str(minus.index(head) + 1) + rest)))
        if head in "STUVWXYZs":
            out.append((text, "count", int(str("STUVWXYZs".index(head) + 1) + rest)))
    assert "".join(p[0] for p in out) == packed
    return out


def unpack(packed):
    values, step = [], 0
    for _, kind, number in pieces(packed):
        if kind == "value":
            values.append(number)
        elif kind == "step":
            step = number
            values.append(values[-1] + step)
        else:
            values += [values[-1] + step * k for k in range(1, number)]
    return values


class Plot:
    """A frame from (x0, y0) to (x1, y1) in centimetres for the numbers xs = (from, to) and ys = (from, to)."""

    def __init__(self, c, box, xs, ys):
        self.c, self.box, self.xs, self.ys = c, box, xs, ys

    def at(self, x, y):
        x0, y0, x1, y1 = self.box
        return (x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0))

    def axes(self, xticks=(), yticks=(), xlabel="", ylabel="", fx=str, fy=str, grid=False):
        x0, y0, x1, y1 = self.box
        c = self.c
        for y in yticks:
            _, v = self.at(0, y)
            if grid:
                c.segment((x0, v), (x1, v), color="light", width=0.5)
            c.segment((x0 - 0.09, v), (x0, v), color="ink", width=0.6)
            c.text((x0 - 0.16, v), fy(y), pos="left", gap=0, size=FINE, tick=True)
        for x in xticks:
            u, _ = self.at(x, 0)
            c.segment((u, y0 - 0.09), (u, y0), color="ink", width=0.6)
            c.text((u, y0 - 0.32), STRUT + fx(x), size=FINE, tick=True)
        c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.8)
        if xlabel:
            c.text(((x0 + x1) / 2, y0 - 0.78), STRUT + xlabel)
        if ylabel:
            c.text((x0 - 0.1, y1 + 0.33), STRUT + ylabel, pos="right", gap=0)

    def dots(self, points, r=1.1, color=RAW, hollow=False):
        for x, y in points:
            self.c.point(self.at(x, y), color=color, r=r, hollow=hollow)

    def line(self, points, color=CHOSEN, width=1.4, dash="solid"):
        self.c.path([self.at(x, y) for x, y in points], color=color, width=width, dash=dash)


def number(c, x, y, k, color=CHOSEN, r=0.23):
    """The number of a question in a small disc."""
    c.circle((x, y), r, n=40, fill=tint(color, 0.85), color=color, width=1.0)
    c.text((x, y), str(k), size=FINE)


def cup(c, x, y, w, h, level, fill, taper=0.1, edge="ink", width=1.0):
    """A clear cup with straight walls, seen from the side. (x, y) is the middle of its foot; level is a share of the height."""
    a, b = w / 2 * (1 - taper), w / 2
    wide = a + (b - a) * level
    c.polygon([(x - a, y), (x + a, y), (x + wide, y + level * h), (x - wide, y + level * h)], fill=fill, color=None, layer=FILL)
    c.segment((x - wide, y + level * h), (x + wide, y + level * h), color="muted", width=0.7)
    c.path([(x - b, y + h), (x - a, y), (x + a, y), (x + b, y + h)], color=edge, width=width)


TIMES, READINGS, MENDED = run("vo201")
assert (len(TIMES), MENDED, round(TIMES[-1], 3), READINGS[-1]) == (133, 13, 66.0, 0.1598)
assert all(abs(b - a - 0.5) < 1e-3 for a, b in zip(TIMES, TIMES[1:], strict=False))
VALUES = unpack(LONG)
assert unpack(SHORT) == [102, 127, 139, 139, 128, 117, 120] and (len(VALUES), VALUES[-1]) == (53, 128) and len(LONG) == 53

__all__ = ["BAD", "CHOSEN", "FINE", "GOOD", "LONG", "LOST", "PAPER", "PITCH", "RAW", "READINGS", "SHORT", "STRUT", "TIMES", "VALUES",
           "Plot", "card", "code", "cross", "cup", "lines", "number", "page", "pieces", "row", "run", "strip", "text_of", "tick",
           "tint", "tt", "unpack"]
