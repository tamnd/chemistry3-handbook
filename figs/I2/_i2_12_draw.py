"""I2, Chapter 12: small drawings that many figures of the chapter share. The colours of the ligands and the ions, a scale of times in powers of
ten, and a crowd of free ligands."""

import math

from _i2 import STRUT
from _i2_11_draw import EDGE, SHORE, SEA, WATER_HUE, arrow, dot, flat, panel, seat                       # noqa: F401
from _i2_12 import DAY, WATER, YEAR

from chb.figlib import tint

AMMONIA, BROMIDE, CYANIDE = "#1D4ED8", "#B45309", "#334155"
OLD, NEW = "#1D4ED8", "#B45309"                                    # the ligand that goes, the newcomer
FAST, SLOW = "#0F6868", "#BE123C"
IN, OUT = "#7C3AED", "#0F6868"
TWO_PLUS, THREE_PLUS = "#1D4ED8", "#BE123C"

KNOWN = (("light goes 30 cm", 1e-9), ("a flash of a camera", 1e-3), ("a heartbeat", 1.0), ("a day", DAY), ("a human life", 80 * YEAR))


def hue(ion):
    return TWO_PLUS if WATER[ion][0] == 2 else THREE_PLUS


def rounded(p, r, about):
    """The point r away from about, in the direction of p."""
    d = math.dist(p, about) or 1.0
    return about[0] + r * (p[0] - about[0]) / d, about[1] + r * (p[1] - about[1]) / d


def times(c, x0, x1, y, lo, hi, grid=None):
    """A line of times from 10^lo to 10^hi seconds with a mark at each power and a word at some. Gives the place of a time."""
    at = lambda t: x0 + (math.log10(t) - lo) / (hi - lo) * (x1 - x0)
    c.segment((x0, y), (x1, y), color="ink", width=1.1)
    for k in range(math.ceil(lo), math.floor(hi) + 1):
        c.segment((at(10.0**k), y), (at(10.0**k), y - 0.1), color="ink", width=0.9)
        if grid:
            c.segment((at(10.0**k), y), (at(10.0**k), grid), color="light", width=0.6)
    for word, t in (("1 ns", 1e-9), (r"1 µs", 1e-6), ("1 ms", 1e-3), ("1 s", 1.0), ("1 day", DAY), ("1 year", YEAR), ("1000 years", 1000 * YEAR)):
        if 10.0**lo <= t <= 10.0**hi * 1.01:
            c.segment((at(t), y + 0.06), (at(t), y - 0.16), color="ink", width=1.3)
            c.text((at(t), y - 0.42), STRUT + word, gap=0)
    return at


def square_card(c, p, hue_, words="", s=0.2, fill=None):
    c.rounded_rect(p[0] - s, p[1] - s, p[0] + s, p[1] + s, 0.03, fill=fill or tint(hue_, 0.75), color=hue_, width=1.0)
    if words:
        c.text(p, STRUT + words, gap=0, color=hue_)
