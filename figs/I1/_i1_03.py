"""Shared by the figures of I1, Chapter 3: the redox maps of the elements and the labels on the bottles.

Every height comes from the data set heats-i1 (data/I1/heats-i1), with the single values of the edition of 1982 that the
chapter cites. `near` stops the drawing when a printed number and the computed one do not agree.
"""

import importlib.util
import os
import re

from chb.figlib import chem as ch
from chb.figlib import elements as el
from chb.figlib import physics as ph
from chb.figlib import tint

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("heats_i1", os.path.join(HERE, "..", "..", "data", "I1", "heats-i1", "fetch.py"))
_data = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_data)

F = _data.F                                              # kJ/mol for one volt
G = {row["species"]: float(row["dfG_kcal"]) * _data.CAL for row in _data.rows()} | _data.CITED
MAPS = {key: [(z, name.split("(")[0], h) for z, name, h in sorted(points)]
        for key, points in _data.heights(_data.rows(), G).items()}                # (element, medium): low number first
UP, DOWN = el.role("heat in"), el.role("heat out")
PULL, PUSH, MARK = "#1D4ED8", "#B3471B", "#0F6868"
WRONG = "#BE123C"
GOLD = "#F5C518"
ACID, BASE = PULL, "#86198F"                             # the two media, with a word or a dash beside the colour
FINE = "footnotesize"
STRUT = r"\strut "


def tex(species):
    """The formula of a species in math."""
    return ch.tex(species)


def near(value, printed, digits=3, slack=None):
    """The printed number as TeX with a true minus sign. It must be near to the computed one."""
    assert abs(value - printed) <= (0.6 * 10 ** -digits if slack is None else slack), (value, printed)
    return f"{printed:.{digits}f}"


def height(element, medium, z):
    return next(h for n, _, h in MAPS[element, medium] if n == z)


def slope(element, medium, high, low):
    """The potential of the step from the number `high` to the number `low`, in volts."""
    return (height(element, medium, high) - height(element, medium, low)) / (high - low)


def page(c, width, height_in):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height_in)


def signed(z):
    """An oxidation number with its sign in front."""
    return "0" if z == 0 else (f"+{z}" if z > 0 else f"-{-z}")


def frame(c, box, xr, yr, yticks, xticks=None, name="z", yname="h", grid=True, xat=None):
    """The frame of a redox map: the oxidation number to the right, the height in volts upward."""
    f = ph.Frame(c, xr, yr, box=box)
    xs = list(xticks if xticks is not None else range(int(xr[0] + 0.99), int(xr[1]) + 1))
    f.axes(name, yname, "", "V", xticks=xs, yticks=yticks, xticklabels=[signed(z) for z in xs], grid=grid, xat=xat)
    return f


def trace(f, points, color=PULL, width=1.6, dash="solid"):
    """The line of a map through its points (z, height)."""
    f.c.path([f(z, h) for z, h in points], color=color, width=width, dash=dash)


def dot(f, z, h, name=None, pos="above", kind="plain", color=PULL, r=2.8, gap=4, size=FINE, ink=None):
    """A point of a map. kind: "hill" is a full brown dot, "valley" a teal ring, "plain" a full dot in `color`."""
    p = f(z, h)
    if kind == "hill":
        f.c.point(p, r=r + 0.4, color=PUSH)
    elif kind == "valley":
        f.c.point(p, r=r + 0.4, color=MARK, hollow=True)
    else:
        f.c.point(p, r=r, color=color)
    if name:
        name = re.sub(r"(\\ )(-\d[\d.]*)", r"\1{\2}", name)               # a sign and not a minus between two things
        f.c.label(p, name, pos=pos, gap=gap, size=size, color=ink or "ink", halo=True)


def bottle(c, x, y, w, h, colour, cap):
    """A bottle with a plain body, w wide and h high, that stands with its lower left corner at (x, y)."""
    m, r = x + w / 2, 0.18 * w
    body = 0.74 * h
    c.path([(x + r, y), (x + w - r, y), (x + w, y + r), (x + w, y + body - r), (m + 0.17 * w, y + body + 0.1 * h),
            (m - 0.17 * w, y + body + 0.1 * h), (x, y + body - r), (x, y + r)], closed=True, fill=tint(colour, 0.55), width=1.2)
    c.polygon([(m - 0.21 * w, y + body + 0.1 * h), (m + 0.21 * w, y + body + 0.1 * h), (m + 0.21 * w, y + h),
               (m - 0.21 * w, y + h)], fill=cap, width=1.0)


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.14, **kw):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width, **kw)


def lines(c, x, y, words, step=0.48, size=FINE, **kw):
    """Words on lines under each other, from the left edge x and the first line y."""
    for i, row in enumerate(words):
        c.text((x, y - i * step), row, pos=kw.get("pos", "right"), gap=0, size=size, color=kw.get("color", "ink"))
