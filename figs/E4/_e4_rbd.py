"""Shared by the figures of Chapter 10 of E4: a page and a plot in centimetres, the map of iron from the tables NBS 270, the four buffers
from data/E4/mineral-energies, and the small drawings that come back: a stone, a wave, a leaf, a grain.

Red, green and black are the three colours of iron, and each has its word beside it. Water is blue and melt is orange, as in the whole
volume. A measured point is a full dot. An invented or a computed point is an open ring, and the caption says which. No picture shows a
real stone.
"""

import csv
import math
import os
import re

import numpy as np
from chb.figlib import BACK, FILL, FULL, LABEL, MARK, figure, tint

INK, GREY, PALE = "#1F2328", "#6B7280", "#D1D5DB"
RED, GREEN, BLACK = "#B4442B", "#4D7C0F", "#3F3F46"          # Fe3+ in a solid, Fe2+ in a mineral, magnetite and carbon
BROWN, METAL, SULFUR = "#A16207", "#57606B", "#B59410"
MELT, WATER, LEAF, BAD = "#EA580C", "#2B6CB0", "#15803D", "#BE123C"
OXYGEN = "#0F766E"
W = 13.46                                                    # the width of a full figure in centimetres
STRUT = r"\strut "                                           # keeps the words of a row on one line
FINE = "footnotesize"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
RGAS, FARADAY = 8.314462618, 96485.33212
KELVIN = 273.15


# ------------------------------------------------------------------------------------------ the page
def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, text, pos="center", color=INK, **more):
    """Words with their middle, their left end (pos="right") or their right end (pos="left") at (x, y)."""
    more.setdefault("gap", 0)
    c.text((x, y), STRUT + text, pos=pos, color=color, **more)


def lines(c, x, y, texts, step=0.46, **kw):
    """Lines of words under each other. (x, y) is the first one, by default its left end."""
    kw.setdefault("pos", "right")
    for k, text in enumerate(texts):
        words(c, x, y - k * step, text, **kw)


def bold(c, x, y, text, **kw):
    words(c, x, y, rf"\textbf{{{text}}}", **kw)


def number(v, form="{:g}"):
    """A number with a true minus sign."""
    s = form(v) if callable(form) else form.format(v)
    return "$-$" + s[1:] if s.startswith("-") else s


def signed(v, form="{:+g}"):
    """A number with its sign, plus too; zero has none."""
    return "0" if v == 0 else number(v, form)


def ten(k):
    """A tick 10^k."""
    return "1" if k == 0 else f"10$^{{{k if isinstance(k, str) else format(k, 'g')}}}$"


def ion(charge):
    return rf"Fe$^{{{charge}+}}$"


HEM, MAG, MUD = "Fe$_2$O$_3$", "Fe$_3$O$_4$", "Fe(OH)$_3$"


def rect(c, x0, y0, x1, y1, color=INK, fill=None, width=1.0, layer=FILL, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=fill, width=width, layer=layer, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.14):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=FILL)


def way(c, p, q, color=INK, width=1.4, **kw):
    """An arrow from p to q."""
    c.arrow(p, q, color=color, width=width, **kw)


def cross(c, x, y, s=0.45, color=BAD, width=3.0):
    """The red cross of a wrong picture."""
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=width, layer=LABEL)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=width, layer=LABEL)


def ball(c, x, y, r, color, text="", k=0.72, width=1.1, layer=FILL, **kw):
    """An atom or an ion as a circle of the radius r in centimetres, with a word in it."""
    c.circle((x, y), r, color=color, fill=tint(color, k), width=width, layer=layer)
    if text:
        words(c, x, y, text, **kw)


def ring(c, p, color=INK, r=0.09, width=1.4):
    """An open ring: an invented or a computed point."""
    c.circle(p, r, color=color, fill="white", width=width, layer=MARK)


# ------------------------------------------------------------------------------------------ small drawings
def blob(x, y, r, seed, n=11, rough=0.16, flat=1.0):
    """The outline of a stone with n corners round (x, y)."""
    rng = np.random.default_rng(seed)
    a = np.linspace(0, 2 * math.pi, n, endpoint=False) + rng.uniform(-0.12, 0.12, n)
    d = r * (1 + rng.uniform(-rough, rough, n))
    return [(x + d[k] * math.cos(a[k]), y + flat * d[k] * math.sin(a[k])) for k in range(n)]


def stone(c, x, y, r, color, seed=1, k=0.35, flat=0.8, width=1.1, edge=None, **kw):
    c.polygon(blob(x, y, r, seed, flat=flat, **kw), fill=tint(color, k), color=edge or color, width=width, layer=FILL)


def waves(c, x0, x1, y, color=WATER, width=1.0, step=0.6, high=0.06):
    """The surface of a water."""
    n = max(8, int((x1 - x0) / step * 16))
    c.path([(x0 + (x1 - x0) * i / n, y + high * math.sin(2 * math.pi * (x1 - x0) * i / n / step)) for i in range(n + 1)], color=color, width=width)


def leaf(c, x, y, s=0.45, turn=0.0, color=LEAF, k=0.55):
    """A leaf as two arcs and a rib."""
    pts = [(t, 0.32 * math.sin(math.pi * (t + 1) / 2)) for t in np.linspace(-1, 1, 17)]
    pts += [(-u, -v) for u, v in pts[1:-1]]
    co, si = math.cos(turn), math.sin(turn)
    put = lambda p: (x + s * (co * p[0] - si * p[1]), y + s * (si * p[0] + co * p[1]))  # noqa: E731
    c.polygon([put(p) for p in pts], fill=tint(color, k), color=color, width=0.9, layer=FILL)
    c.segment(put((-1.25, 0)), put((0.8, 0)), color=color, width=0.9, layer=MARK)


def rows(folder, name):
    """The rows of data/E4/FOLDER/extract/NAME as dictionaries. Lines that begin with # are notes."""
    with open(os.path.join(ROOT, "data", "E4", folder, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


# ------------------------------------------------------------------------------------------ a plot
class Plot:
    """A frame (x0, y0, x1, y1) in centimetres for the numbers xs = (from, to) and ys = (from, to)."""

    def __init__(self, c, frame, xs, ys):
        self.c, self.frame, self.xs, self.ys = c, frame, xs, ys

    def at(self, x, y):
        x0, y0, x1, y1 = self.frame
        return (x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0))

    def axes(self, xticks=(), yticks=(), xlabel="", ylabel="", fx="{:g}", fy="{:g}", left=True, bottom=True):
        x0, y0, x1, y1 = self.frame
        c = self.c
        for y in yticks:
            v = self.at(0, y)[1]
            c.segment((x0 - 0.09, v), (x0, v), color="ink", width=0.6)
            c.text((x0 - 0.16, v), number(y, fy), pos="left", gap=0, size=FINE, tick=True)
        for x in xticks:
            u = self.at(x, 0)[0]
            c.segment((u, y0 - 0.09), (u, y0), color="ink", width=0.6)
            c.text((u, y0 - 0.32), STRUT + number(x, fx), size=FINE, tick=True)
        if left:
            c.segment((x0, y0), (x0, y1), color="ink", width=0.8)
        if bottom:
            c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
        if xlabel:
            c.text(((x0 + x1) / 2, y0 - (0.8 if xticks else 0.3)), STRUT + xlabel)
        if ylabel:
            c.text((x0 - 0.1, y1 + 0.32), STRUT + ylabel, pos="right", gap=0)

    def line(self, p, q, color=INK, width=1.4, dash="solid", **kw):
        self.c.segment(self.at(*p), self.at(*q), color=color, width=width, dash=dash, **kw)

    def points(self, xs, ys, color=INK, width=1.6, dash="solid", **kw):
        self.c.path([self.at(u, v) for u, v in zip(xs, ys, strict=True)], color=color, width=width, dash=dash, **kw)

    def field(self, corners, fill):
        self.c.path([self.at(*p) for p in corners], closed=True, color=None, fill=fill, layer=BACK)

    def text(self, x, y, text, color=INK, pos="center", **kw):
        words(self.c, *self.at(x, y), text, color=color, pos=pos, **kw)

    def ring(self, x, y, color=INK, name="", side="right", gap=0.22):
        """An open ring with its letter on a white ground."""
        u, v = self.at(x, y)
        ring(self.c, (u, v), color)
        if name:
            bold(self.c, u + (gap if side == "right" else -gap), v, name, pos=side)


# ------------------------------------------------------------------------------------------ the map of iron
S = math.log(10) * RGAS * 298.15 / FARADAY                   # V for a factor of ten or for one unit of pH


def gibbs():
    """{species: kJ/mol} of thermo/nbs270.yaml, the tables NBS 270 at 25 °C."""
    with open(os.path.join(ROOT, "thermo", "nbs270.yaml"), encoding="utf-8") as fh:
        return {n: float(v) for n, v in re.findall(r"(?m)^  (\S+): \{.*?dfG: (-?[0-9.]+)", fh.read())}


def borders(lg=-6.0):
    """The borders of iron for 10^lg mol/L: V at pH 0, the pH of the upright line, and the two points where three forms meet."""
    e, k = gibbs(), 1000 / FARADAY
    fe2, fe3, hem, mag, h2o = (e[n] for n in ("Fe^2+(aq)", "Fe^3+(aq)", "Fe2O3(cr)", "Fe3O4(cr)", "H2O(l)"))
    b = {
        "fe": k * fe2 / 2 + S / 2 * lg,                      # Fe2+ and iron, level
        "ion": k * (fe3 - fe2),                              # Fe3+ and Fe2+, level
        "mag2": -k * (3 * fe2 + 4 * h2o - mag) / 2 - 1.5 * S * lg,
        "hem2": -k * (2 * fe2 + 3 * h2o - hem) / 2 - S * lg,
        "hemmag": -k * (2 * mag + h2o - 3 * hem) / 2,
        "magfe": -k * (4 * h2o - mag) / 8,
        "o2": -k * h2o / 2,
    }
    b["up"] = -(1000 * (2 * fe3 + 3 * h2o - hem) / (math.log(10) * RGAS * 298.15) + 2 * lg) / 6
    b["p1"] = (b["magfe"] - b["fe"]) / S
    b["p2"] = (b["hem2"] - b["hemmag"]) / S / 2
    b["e2"] = b["hemmag"] - S * b["p2"]
    return b


IRON = borders()
assert [round(IRON[k], 3) for k in ("fe", "ion", "mag2", "hem2", "hemmag", "magfe", "o2")] == [-0.586, 0.769, 1.412, 1.013, 0.214, -0.087, 1.229]
assert [round(IRON[k], 2) for k in ("up", "p1", "p2")] == [1.37, 8.45, 6.75]
assert round(borders(0)["hem2"], 3) == 0.658                 # eq:rbd-iron-line


class Map(Plot):
    """The map of iron in a frame, with its fields in the colours of the chapter."""

    def __init__(self, c, frame, xs=(0, 12), ys=(-0.8, 1.2), b=IRON):
        super().__init__(c, frame, xs, ys)
        self.b = b
        r, lo, hi = xs[1], ys[0], ys[1]
        p1, p2 = (b["p1"], b["fe"]), (b["p2"], b["e2"])
        m, h = (r, b["magfe"] - S * r), (r, b["hemmag"] - S * r)
        foot, top = (b["up"], b["hem2"] - 3 * S * b["up"]), (b["up"], hi)
        self.field([(0, lo), (0, b["fe"]), p1, m, (r, lo)] if m[1] > lo else [(0, lo), (0, b["fe"]), p1, ((b["magfe"] - lo) / S, lo)], tint(METAL, 0.7))
        self.field([(0, b["fe"]), p1, p2, foot, (0, b["ion"])], tint(WATER, 0.9))
        self.field([(0, b["ion"]), foot, top, (0, hi)], tint(BROWN, 0.85))
        self.field([p2, p1, m, h], tint(BLACK, 0.62))
        self.field([top, foot, p2, h, (r, hi)], tint(RED, 0.72))
        for p, q in (((0, b["fe"]), p1), (foot, top), (foot, p2), ((0, b["ion"]), foot), (p2, p1), (p1, m), (p2, h)):
            self.line(p, q)

    def water(self, names=True, upper=3.3, lower=2.3):
        b, r = self.b, self.xs[1]
        for e in (b["o2"], 0):
            a = max(0, (e - self.ys[1]) / S)
            self.line((a, e - S * a), (r, e - S * r), color=WATER, width=1.0, dash="dashed")
        if names:
            self.text(upper, 0.80, "water gives oxygen", pos="right", color=WATER)
            self.text(lower, -0.41, "water gives hydrogen", pos="right", color=WATER)

    def sheet(self, xt=(0, 2, 4, 6, 8, 10, 12), yt=(-0.8, -0.4, 0, 0.4, 0.8, 1.2)):
        self.axes(xt, yt, "pH", "potential against SHE, V")


# ------------------------------------------------------------------------------------------ the four buffers
PAIRS = {"HM": ("hematite, magnetite", RED), "NNO": ("nickel oxide, nickel", LEAF), "QFM": ("quartz, fayalite, magnetite", BLACK), "IW": ("wüstite, iron", METAL)}


def energies():
    """{mineral: {K: kJ/mol}}"""
    out = {}
    for r in rows("mineral-energies", "minerals.csv"):
        out.setdefault(r["mineral"], {})[float(r["T_K"])] = float(r["dfG_kJ_per_mol"])
    return out


ENERGY = energies()


def energy(mineral, kelvin):
    """The Gibbs energy of formation at a temperature between two columns of the table, on a straight line."""
    d = sorted(ENERGY[mineral].items())
    return float(np.interp(kelvin, [t for t, _ in d], [g for _, g in d]))


def price(pair, celsius):
    """log10 of the oxygen fugacity in bar that the pair holds (eq:rbd-buffer)."""
    t = celsius + KELVIN
    g = {
        "HM": 6 * energy("hematite", t) - 4 * energy("magnetite", t),
        "NNO": 2 * energy("bunsenite", t),
        "QFM": 2 * energy("magnetite", t) + 3 * energy("quartz", t) - 3 * energy("fayalite", t),
        "IW": 2 * energy("wustite", t),
    }[pair]
    return 1000 * g / (math.log(10) * RGAS * t)


assert [round(price(p, 1000), 2) for p in PAIRS] == [-5.60, -10.36, -11.04, -14.86]
assert [round(price(p, 1200), 2) for p in PAIRS] == [-2.80, -7.77, -8.33, -11.92]

__all__ = ["BACK", "BAD", "BLACK", "BROWN", "FILL", "FINE", "FULL", "GREEN", "GREY", "HEM", "INK", "IRON", "KELVIN", "LABEL", "LEAF", "MAG", "MARK", "MELT", "METAL", "MUD", "Map", "OXYGEN", "PAIRS", "PALE", "Plot", "RED", "RGAS", "S",
           "STRUT", "SULFUR", "W", "WATER", "ball", "blob", "bold", "borders", "card", "cross", "energy", "figure", "ion", "leaf", "lines", "math", "np", "number", "page", "price", "rect", "ring", "rows", "signed", "stone",
           "ten", "tint", "waves", "way", "words"]
