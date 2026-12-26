"""Shared by the figures of A3, Chapter 1: a graph, a cup, a lamp, a screen, a diode and the panels of three views.
All sizes are in centimetres of the page (_a3.page)."""

import math

from _a3 import ANALYTE, STRUT, page, tint
from _a3_numbers import share, value
from chb.figlib import physics as ph
from chb.figlib import style

GLASS, WATER, LIGHT, BODY = "#5B6472", "#D9EDFB", "#F5C542", "#374151"


def plot(c, box, xr, yr, xt=(), yt=(), xname="", yname="", xl=None, yl=None, grid=True, xat=None, head="", drop=0.82):
    """A graph with its lower left and upper right corners at box. Gives the frame: f(x, y) is a place on the page."""
    f = ph.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl, grid=grid, xat=xat, over=0.15)
    if yname:
        c.text((box[0] - 0.25, box[3] + 0.42), STRUT + yname, pos="right", color="mutedtext")
    if xname:
        c.text(((box[0] + box[2]) / 2, box[1] - drop), STRUT + xname, color="mutedtext")
    if head:
        c.text(((box[0] + box[2]) / 2, box[3] + (0.95 if yname else 0.42)), STRUT + head)
    return f


def dots(f, xs, ys, colour=ANALYTE, r=0.085, hollow=False, width=1.1):
    for x, y in zip(xs, ys, strict=True):
        f.c.circle(tuple(f(x, y)), r, n=20, fill="white" if hollow else colour, color=colour, width=width)


def cell(c, x, y, w, h, fill=WATER, level=0.8, edge=GLASS):
    """A cup from the side, open at the top, with its lower left corner at (x, y)."""
    if level:
        c.polygon([(x, y), (x + w, y), (x + w, y + level * h), (x, y + level * h)], fill=fill, color=fill, width=0.2)
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], color=edge, width=1.6)


def lamp(c, x, y, r=0.32, rays=True):
    """A lamp with its middle at (x, y)."""
    if rays:
        for k in range(8):
            a = math.pi * k / 4 + math.pi / 8
            c.segment((x + 1.3 * r * math.cos(a), y + 1.3 * r * math.sin(a)), (x + 1.75 * r * math.cos(a), y + 1.75 * r * math.sin(a)),
                      color="#A16207", width=1.0)
    c.circle((x, y), r, fill="#FDE68A", color="#A16207", width=1.2)


def screen(c, x, y, words, w=2.2, h=0.8, colour="#374151"):
    """The screen of an instrument with its middle at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.1, fill="#EEF4E8", color=colour, width=1.4)
    c.text((x, y), STRUT + words)


def diode(c, x, y, h=0.9, side=1, colour="#0F6868"):
    """A diode seen from the side: a black plate with its light side to the left for side=1, and two legs."""
    c.polygon([(x, y - h / 2), (x + 0.24 * side, y - h / 2), (x + 0.24 * side, y + h / 2), (x, y + h / 2)], fill=tint(colour, 0.45), color=colour, width=1.2)
    for d in (-0.2, 0.2):
        c.segment((x + 0.24 * side, y + d), (x + 0.6 * side, y + d), color=colour, width=1.1)


def panel(c, a, b, y0, y1, head="", foot=""):
    """A pale frame with a word above and below."""
    c.path([(a, y0), (b, y0), (b, y1), (a, y1)], color="light", width=style.AXIS, closed=True, layer=0)
    if head:
        c.text(((a + b) / 2, y1 + 0.35), STRUT + head)
    if foot:
        c.text(((a + b) / 2, y0 - 0.37), STRUT + foot, color="mutedtext")


def grey(number):
    """The colour of a value from 0 to 255 of a grey picture."""
    n = round(number)
    return f"#{n:02X}{n:02X}{n:02X}"


def bent(x, r=1.18):
    """The model detector of this chapter: straight at first, then a bend, then a roof at 1.20. x is a concentration."""
    s = 0.04 * x / r
    return 0.02 + r * s / (1 + s ** 6) ** (1 / 6)


__all__ = ["BODY", "GLASS", "LIGHT", "WATER", "bent", "cell", "diode", "dots", "grey", "lamp", "page", "panel", "plot", "screen", "share", "value"]
