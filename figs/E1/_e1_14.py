"""Shared by the figures of E1 Chapter 14: cups, syringes, jars, a scale and an orange, in centimetres."""

import math

from _e1 import WATER

from chb.figlib import FILL, tint

STRUT = r"\strut "
IODINE, BLUE, JUICE, ORANGE, STEEL = "#8A4B12", "#2B3A75", "#F4C04A", "#E8862E", "#C9CED6"
CLEAR = tint(WATER, 0.82)
GOOD, STOP = "#0F6868", "#BE123C"


def say(c, x, y, words, colour="ink", pos="center"):
    c.text((x, y), STRUT + words, pos=pos, color=colour, gap=0)


def box(c, x0, y0, x1, y1, fill="white", colour="ink", width=0.8):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=FILL)


def cup(c, x, y, w=1.3, h=1.5, level=0.6, fill=CLEAR):
    """A clear cup with the middle of its floor at (x, y). level is the height of the liquid as a part of h. Gives the height of its surface."""
    def half(t):
        return w * (0.38 + 0.12 * t)
    if level:
        c.path([(x - half(0), y), (x + half(0), y), (x + half(level), y + level * h), (x - half(level), y + level * h)], closed=True, color=None, fill=fill, layer=FILL)
        c.segment((x - half(level), y + level * h), (x + half(level), y + level * h), color="muted", width=0.6)
    c.path([(x - half(1), y + h), (x - half(0), y), (x + half(0), y), (x + half(1), y + h)], color="ink", width=1.1)
    return y + level * h


def jar(c, x, y, w=1.4, h=1.7, level=0.6, fill=CLEAR, lid=True):
    """A jar with straight walls and a lid."""
    if level:
        c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * h), (x - w / 2, y + level * h)], closed=True, color=None, fill=fill, layer=FILL)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color="ink", width=1.1)
    if lid:
        c.rounded_rect(x - w / 2 - 0.08, y + h, x + w / 2 + 0.08, y + h + 0.24, 0.05, color="ink", width=0.9, fill=STEEL)
    return y + level * h


def bottle(c, x, y, w=0.9, h=1.7, fill=IODINE, words="I"):
    """A small bottle with a cap and a label with one letter."""
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.68 * h), (x + 0.2 * w, y + 0.8 * h), (x - 0.2 * w, y + 0.8 * h), (x - w / 2, y + 0.68 * h)],
           closed=True, color="ink", width=1.0, fill=tint(fill, 0.35), layer=FILL)
    c.rounded_rect(x - 0.27 * w, y + 0.8 * h, x + 0.27 * w, y + h, 0.03, color="ink", width=0.9, fill="#374151")
    box(c, x - 0.38 * w, y + 0.14 * h, x + 0.38 * w, y + 0.52 * h, width=0.6)
    say(c, x, y + 0.33 * h, words)


def drop(c, x, y, r=0.1, fill=IODINE):
    """A drop that falls, with its point up."""
    pts = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(150, 391, 12)]
    c.path([(x, y + 2.3 * r)] + pts, closed=True, color=None, fill=fill)


def syringe(c, x, tip, length=1.9, r=0.17, frac=0.6, fill=IODINE, letter=""):
    """A syringe that points down, with its tip at (x, tip) and no needle."""
    y0 = tip + 0.25
    c.path([(x - r, y0), (x + r, y0), (x + r, y0 + frac * length), (x - r, y0 + frac * length)], closed=True, color=None, fill=fill, layer=FILL)
    c.path([(x - r, y0 + length), (x - r, y0), (x - 0.05, y0), (x - 0.05, tip), (x + 0.05, tip), (x + 0.05, y0), (x + r, y0), (x + r, y0 + length)], color="ink", width=0.9)
    c.segment((x - 1.9 * r, y0 + length), (x + 1.9 * r, y0 + length), color="ink", width=1.2)
    c.segment((x - r, y0 + frac * length), (x + r, y0 + frac * length), color="ink", width=2.2)
    top = y0 + length + 0.15 + 0.55 * frac * length
    c.segment((x, y0 + frac * length), (x, top), color="ink", width=1.3)
    c.segment((x - 1.5 * r, top), (x + 1.5 * r, top), color="ink", width=1.8)
    for k in range(1, 5):
        c.segment((x + r, y0 + k * length / 5), (x + 0.45 * r, y0 + k * length / 5), color="ink", width=0.5)
    if letter:
        say(c, x + 2.0 * r, y0 + 0.45 * length, letter, pos="right")


def scale(c, x, y, w=2.2, words="200 g"):
    """A kitchen scale with the middle of its foot at (x, y). Gives the height of its plate."""
    c.path([(x - 0.42 * w, y), (x + 0.42 * w, y), (x + 0.36 * w, y + 0.5), (x - 0.36 * w, y + 0.5)], closed=True, color="ink", width=1.0, fill="#E5E7EB", layer=FILL)
    c.segment((x - 0.5 * w, y + 0.55), (x + 0.5 * w, y + 0.55), color="ink", width=2.2)
    say(c, x, y + 0.24, words)
    return y + 0.6


def orange(c, p, r=0.55):
    """A whole orange with a leaf."""
    c.circle(p, r, color="ink", width=0.9, fill=ORANGE)
    c.path([(p[0], p[1] + r), (p[0] + 0.45 * r, p[1] + 1.5 * r), (p[0] + 0.95 * r, p[1] + 1.35 * r), (p[0] + 0.55 * r, p[1] + 1.02 * r)], closed=True, color="ink", width=0.7, fill="#5C9A4A")
    for k in range(7):
        a = math.radians(200 + 23 * k)
        c.circle((p[0] + 0.62 * r * math.cos(a), p[1] + 0.62 * r * math.sin(a)), 0.02, color=None, fill="#B45309")


def half(c, p, r=0.55):
    """Half an orange, seen on the cut."""
    c.circle(p, r, color="ink", width=0.9, fill=ORANGE)
    c.circle(p, 0.86 * r, color=None, fill="#FFF3DC")
    for k in range(8):
        a = [math.radians(45 * k + d) for d in (4, 14, 23, 32, 41)]
        c.path([(p[0] + 0.1 * r * math.cos(a[2]), p[1] + 0.1 * r * math.sin(a[2]))] + [(p[0] + 0.78 * r * math.cos(t), p[1] + 0.78 * r * math.sin(t)) for t in a],
               closed=True, color=None, fill="#F2A33C")


def carton(c, x, y, w=1.1, h=1.9, words="juice"):
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.75 * h), (x + 0.3 * w, y + h), (x - 0.3 * w, y + h), (x - w / 2, y + 0.75 * h)], closed=True,
           color="ink", width=1.0, fill=tint(ORANGE, 0.7), layer=FILL)
    c.segment((x - w / 2, y + 0.75 * h), (x + w / 2, y + 0.75 * h), color="ink", width=0.7)
    say(c, x, y + 0.36 * h, words)


def tick(c, p, s=0.18, colour=GOOD):
    c.path([(p[0] - s, p[1]), (p[0] - 0.25 * s, p[1] - 0.8 * s), (p[0] + 1.1 * s, p[1] + s)], color=colour, width=2.0)


def cross(c, p, s=0.16, colour=STOP):
    c.segment((p[0] - s, p[1] - s), (p[0] + s, p[1] + s), color=colour, width=2.0)
    c.segment((p[0] - s, p[1] + s), (p[0] + s, p[1] - s), color=colour, width=2.0)


def bars(c, f, items, w=0.56, fill="#9DB4E0", colour="#1D4ED8"):
    """Bars in a frame of `physics`, the k-th from k to k + 1. items are values."""
    for k, v in enumerate(items):
        a, b = k + 0.5 - w / 2, k + 0.5 + w / 2
        c.path([f(a, 0), f(b, 0), f(b, v), f(a, v)], closed=True, color=colour, width=0.8, fill=fill, layer=FILL)


__all__ = ["BLUE", "CLEAR", "GOOD", "IODINE", "JUICE", "ORANGE", "STEEL", "STOP", "STRUT", "bars", "bottle", "box", "carton", "cross", "cup", "drop", "half", "jar",
           "orange", "say", "scale", "syringe", "tick"]
