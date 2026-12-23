"""Shared by the figures of F5, Chapter 4: plots in centimetres, ticks, the lightness of a colour, and how a colour looks to other eyes.

The drawings do not take their numbers from the Go programs. Ticks and lightness are written here once more in Python, so a picture and a
listing are two ways to one answer.
"""

import csv
import math
from pathlib import Path

from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint

from chb.figlib import FILL

FINE = "footnotesize"
PITCH = 0.19                                               # cm for one character of code
PAPER = "#F6F4EE"
TEX = {"{": r"\{", "}": r"\}", "%": r"\%", "_": r"\_", "#": r"\#", "$": r"\$", "&": r"\&", "\\": r"\textbackslash{}",
       '"': r"\char34{}", "'": r"\char39{}", "-": r"\char45{}", "^": r"\char94{}", "~": r"\char126{}"}
MINUS = "\N{MINUS SIGN}"
RED, GREEN, BLUE, YELLOW, ORANGE = "#C00000", "#008000", "#1D4ED8", "#FFFF00", "#E69F00"

# The invented readings of the dye, as in examples/F5/cmd/04-fading, and the curve near which they lie.
SECONDS = tuple(range(5, 61, 5))
READINGS = (0.205, 0.187, 0.175, 0.159, 0.149, 0.135, 0.127, 0.114, 0.108, 0.099, 0.089, 0.084)
# Two groups with the same mean and the same standard deviation, and one group of ten. All are invented.
ONE_HEAP, TWO_HEAPS = (7, 8, 9, 10, 10, 11, 12, 13), (7.6, 7.8, 8.6, 8.8, 11.2, 11.4, 12.2, 12.4)
TEN = (7, 8, 8, 9, 10, 10, 11, 12, 12, 13)


def fade(t):
    return 0.2217 * math.exp(-0.01628 * t)


def mean(v):
    return sum(v) / len(v)


def spread(v):
    return math.sqrt(sum((x - mean(v)) ** 2 for x in v) / (len(v) - 1))


assert all(abs(fade(t) - a) < 0.0035 for t, a in zip(SECONDS, READINGS))
assert all(mean(g) == 10 and round(spread(g), 6) == 2 for g in (ONE_HEAP, TWO_HEAPS, TEN))


def oxygen():
    """Year, months with a value, and the oxygen in per meg, from the yearly table of the Mauna Loa record."""
    path = Path(__file__).resolve().parents[2] / "data" / "P2" / "scripps-o2-mlo" / "extract" / "yearly.csv"
    with path.open() as f:
        return [(int(r["year"]), int(r["o2_months"]), float(r["o2_per_meg"])) for r in csv.DictReader(f)]


def ticks(lo, hi, n):
    """The multiples of the smallest step of 1, 2, 5, 10 ... that needs no more than n ticks from lo to hi."""
    e = math.floor(math.log10((hi - lo) / n)) - 1
    while True:
        for k in (1, 2, 5):
            step = k * 10.0**e
            a, b = math.ceil(lo / step - 1e-9), math.floor(hi / step + 1e-9)
            if b - a + 1 <= n:
                return [i * step for i in range(a, b + 1)]
        e += 1


assert [round(t, 2) for t in ticks(0.0835, 0.2217, 8)] == [0.10, 0.12, 0.14, 0.16, 0.18, 0.20, 0.22]
assert [round(t) for t in ticks(273, 314, 6)] == [280, 290, 300, 310]


def num(v, digits=0):
    """A number for an axis, with the sign for minus and not a hyphen."""
    s = f"{abs(v):.{digits}f}"
    return (MINUS if v < 0 and float(s) else "") + s


def marks(values, digits=0):
    return [(v, num(v, digits)) for v in values]


# Colours. Numbers go from 0 to 1, and "linear" ones are shares of the light.
def rgb(colour):
    return tuple(int(colour[k:k + 2], 16) / 255 for k in (1, 3, 5))


def linear(v):
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def screen(y):
    y = min(1, max(0, y))
    return 12.92 * y if y <= 0.0031308 else 1.055 * y ** (1 / 2.4) - 0.055


def hexa(v):
    return "#" + "".join(f"{round(255 * min(1, max(0, x))):02X}" for x in v)


def light(colour):
    return sum(w * linear(v) for w, v in zip((0.2126, 0.7152, 0.0722), rgb(colour)))


def lightness(colour):
    y = light(colour)
    return 903.3 * y if y < 0.008856 else 116 * y ** (1 / 3) - 16


def grey(colour):
    return hexa((screen(light(colour)),) * 3)


assert [round(lightness(c)) for c in ("#FF0000", "#00FF00", RED, GREEN, YELLOW, "#FFFFFF")] == [53, 88, 40, 46, 97, 100]

# Machado, Oliveira and Fernandes 2009: how a colour looks to eyes that lack one kind of cone, or have it only in part.
EYES = {
    "green cone, half": (0.547494, 0.607765, -0.155259, 0.181692, 0.781742, 0.036566, -0.01041, 0.027275, 0.983136),
    "no green cone": (0.367322, 0.860646, -0.227968, 0.280085, 0.672501, 0.047413, -0.01182, 0.04294, 0.968881),
    "red cone, half": (0.458064, 0.679578, -0.137642, 0.092785, 0.846313, 0.060902, -0.007494, -0.016807, 1.024301),
    "no red cone": (0.152286, 1.052583, -0.204868, 0.114503, 0.786281, 0.099216, -0.003882, -0.048116, 1.051998),
}


def seen(colour, eyes):
    m, v = EYES[eyes], [linear(x) for x in rgb(colour)]
    return hexa(screen(sum(m[3 * i + j] * v[j] for j in range(3))) for i in range(3))


# Drawing.
def tt(words):
    """Words in the type of a machine, as TeX."""
    return STRUT + r"\texttt{" + "".join(TEX.get(ch, ch) for ch in words) + "}"


def row(c, x, y, words, color="ink", size="", pitch=PITCH):
    """Code that begins at x, one character in each cell."""
    for k, ch in enumerate(words):
        if ch != " ":
            c.text((x + (k + 0.5) * pitch, y), tt(ch), color=color, size=size)


def cross(c, x, y, r=0.17, color=BAD):
    c.segment((x - r, y - r), (x + r, y + r), color=color, width=2.0)
    c.segment((x - r, y + r), (x + r, y - r), color=color, width=2.0)


def tick(c, x, y, r=0.17, color=GOOD):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + 1.1 * r, y + r)], color=color, width=2.0)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.18):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=FILL)


def box(c, x0, y0, x1, y1, fill="white", color="ink", width=0.9, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, layer=FILL, **kw)


def lines(c, x, y, texts, step=0.46, **kw):
    """Lines of words under each other, from the left. (x, y) is the middle of the first one."""
    kw.setdefault("pos", "right")
    for k, words in enumerate(texts):
        c.text((x, y - k * step), STRUT + words, gap=0, **kw)


class Axes:
    """A plot in centimetres: the box from (x0, y0) to (x1, y1) shows the numbers of xr and yr."""

    def __init__(self, c, box, xr, yr, xt=(), yt=(), xlabel="", ylabel="", arrows=True):
        self.c, (self.x0, self.y0, self.x1, self.y1), self.xr, self.yr = c, box, xr, yr
        more = 0.25 if arrows else 0
        draw = c.arrow if arrows else c.segment
        draw((self.x0, self.y0), (self.x1 + more, self.y0), width=1.0)
        draw((self.x0, self.y0), (self.x0, self.y1 + more), width=1.0)
        for v, words in xt:
            x = self(v, yr[0])[0]
            c.segment((x, self.y0), (x, self.y0 - 0.1), width=0.9)
            c.text((x, self.y0 - 0.34), STRUT + words, size=FINE)
        for v, words in yt:
            y = self(xr[0], v)[1]
            c.segment((self.x0, y), (self.x0 - 0.1, y), width=0.9)
            c.text((self.x0 - 0.18, y), STRUT + words, pos="left", gap=0, size=FINE)
        if xlabel:
            c.text(((self.x0 + self.x1) / 2, self.y0 - 0.8), STRUT + xlabel, size=FINE)
        if ylabel:
            c.text((self.x0 + 0.15, self.y1 + 0.32), STRUT + ylabel, pos="right", gap=0, size=FINE)

    def __call__(self, x, y):
        (a, b), (p, q) = self.xr, self.yr
        return self.x0 + (x - a) / (b - a) * (self.x1 - self.x0), self.y0 + (y - p) / (q - p) * (self.y1 - self.y0)

    def line(self, points, **kw):
        kw.setdefault("color", CHOSEN)
        kw.setdefault("width", 1.8)
        self.c.path([self(x, y) for x, y in points], **kw)

    def dot(self, x, y, color=CHOSEN, r=0.07, open_=False):
        self.c.circle(self(x, y), r, color=color, width=1.2, fill="white" if open_ else color)

    def bar(self, x, y, w=0.6, color=CHOSEN, fill=None):
        """A column from the lower edge of the box up to y, w cm wide."""
        (px, py) = self(x, y)
        box(self.c, px - w / 2, self.y0, px + w / 2, py, fill=fill or tint(color, 0.55), color=color)

    def whisker(self, x, lo, hi, color="ink", w=0.14, width=1.4):
        (px, a), (_, b) = self(x, lo), self(x, hi)
        self.c.segment((px, a), (px, b), color=color, width=width)
        for y in (a, b):
            self.c.segment((px - w, y), (px + w, y), color=color, width=width)


def side(values):
    """A sidestep for values that are equal: -0.5 and 0.5 for a pair, 0 for one alone."""
    out, seen_ = [], {}
    for v in values:
        k = seen_[v] = seen_.get(v, 0) + 1
        out.append(k - 1 - (list(values).count(v) - 1) / 2)
    return out


__all__ = [
    "BAD", "BLUE", "CHOSEN", "EYES", "FILL", "FINE", "GOOD", "GREEN", "LOST", "MINUS", "ONE_HEAP", "ORANGE", "PAPER", "PITCH", "RAW", "READINGS", "RED", "SECONDS", "STRUT", "TEN",
    "TWO_HEAPS", "YELLOW", "Axes", "box", "card", "cross", "fade", "grey", "lightness", "lines", "marks", "math", "mean", "num", "oxygen", "page", "rgb", "row", "seen", "side",
    "spread", "tick", "ticks", "tint", "tt",
]
