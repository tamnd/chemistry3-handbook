"""Shared by the figures of Chapter 6 of E4: a page and a plot in centimetres, the pressures from data/E4/mineral-energies, and the small
drawings that come back: a garnet, a blade of kyanite, a grey rock.

Garnet is red, plagioclase is pale blue, kyanite is a strong blue, andalusite is a rose and sillimanite is olive. Each has its word beside it.
Lines from the tables are models. An invented or a computed point is an open ring, a measured one a full dot. No picture shows a real stone.
"""

import csv
import math
import os

import numpy as np
from chb.figlib import BACK, FILL, FULL, LABEL, MARK, figure, tint

INK, GREY, PALE = "#1F2328", "#6B7280", "#D1D5DB"
GARNET, PLAG, MICA = "#B4442B", "#7FA8C9", "#7C5A3A"
KY, AND, SIL = "#1D4ED8", "#BE5A83", "#6B7A1F"               # the three crystals of Al2SiO5
QUARTZ, CARBON = "#94A3B8", "#3F3F46"
MELT, WATER, LEAF, BAD = "#EA580C", "#2B6CB0", "#15803D", "#BE123C"
W = 13.46                                                    # the width of a full figure in centimetres
STRUT = r"\strut "                                           # keeps the words of a row on one line
FINE = "footnotesize"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
RGAS, KELVIN = 8.314462618, 273.15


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


# ------------------------------------------------------------------------------------------ small drawings
def blob(x, y, r, seed, n=11, rough=0.16, flat=1.0):
    """The outline of a stone with n corners round (x, y)."""
    rng = np.random.default_rng(seed)
    a = np.linspace(0, 2 * math.pi, n, endpoint=False) + rng.uniform(-0.12, 0.12, n)
    d = r * (1 + rng.uniform(-rough, rough, n))
    return [(x + d[k] * math.cos(a[k]), y + flat * d[k] * math.sin(a[k])) for k in range(n)]


def ring(c, p, color=INK, r=0.09, width=1.4):
    """An open ring: an invented or a computed point."""
    c.circle(p, r, color=color, fill="white", width=width, layer=MARK)


def garnet(c, x, y, r, k=0.12, edge=GARNET, seed=0):
    """A garnet as the eye sees it: a round grain with flat faces."""
    a = [math.radians(22.5 + 45 * i + seed) for i in range(8)]
    out = [(x + r * math.cos(t), y + r * math.sin(t)) for t in a]
    c.polygon(out, fill=tint(GARNET, k), color=edge, width=1.1, layer=FILL)
    if r > 0.3:
        inner = [(x + 0.5 * r * math.cos(t), y + 0.5 * r * math.sin(t)) for t in a[::2]]
        for i, p in enumerate(inner):
            c.segment(p, inner[(i + 1) % 4], color=edge, width=0.7, layer=MARK)
            c.segment(p, out[2 * i], color=edge, width=0.7, layer=MARK)


def blade(c, x, y, long, wide, turn=0.0, color=KY, k=0.35):
    """A flat long crystal with a line along it."""
    co, si = math.cos(turn), math.sin(turn)
    put = lambda u, v: (x + co * u - si * v, y + si * u + co * v)  # noqa: E731
    h, w = long / 2, wide / 2
    c.polygon([put(-h, -w), put(h - w, -w), put(h, 0), put(h - w, w), put(-h, w)], fill=tint(color, k), color=color, width=0.9, layer=FILL)
    c.segment(put(-h, 0), put(h, 0), color=color, width=0.6, layer=MARK)


def stone(c, x, y, r, color, seed=1, k=0.35, flat=0.8, width=1.1, edge=None, **kw):
    c.polygon(blob(x, y, r, seed, flat=flat, **kw), fill=tint(color, k), color=edge or color, width=width, layer=FILL)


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


# ------------------------------------------------------------------------------------------ pressures from the tables
def energies():
    """{mineral: {K: kJ/mol}}; graphite is the stable form of carbon and has zero."""
    out = {"graphite": {298.15: 0.0, 1500.0: 0.0}}
    for r in rows("mineral-energies", "pressure.csv"):
        out.setdefault(r["mineral"], {})[float(r["T_K"])] = float(r["dfG_kJ_per_mol"])
    return out


ENERGY = energies()
VOLUME = {r["mineral"]: float(r["V_cm3_per_mol"]) for r in rows("mineral-energies", "volumes.csv")}
KA, KS, AS = {"kyanite": -1, "andalusite": 1}, {"kyanite": -1, "sillimanite": 1}, {"andalusite": -1, "sillimanite": 1}
GASP = {"anorthite": -3, "grossular": 1, "kyanite": 2, "quartz": 1}
DIAMOND, SHELL = {"graphite": -1, "diamond": 1}, {"calcite": -1, "aragonite": 1}


def energy(reaction, celsius):
    """The Gibbs energy of a reaction at 1 bar in kJ, on a straight line between two rows of the table."""
    total = 0.0
    for mineral, n in reaction.items():
        d = sorted(ENERGY[mineral].items())
        total += n * float(np.interp(celsius + KELVIN, [t for t, _ in d], [g for _, g in d]))
    return total


def volume(reaction):
    return sum(n * VOLUME[m] for m, n in reaction.items())


def pressure(reaction, celsius, lnk=0.0):
    """eq:gba-line in GPa: kJ over cm3 is GPa times one."""
    return -(energy(reaction, celsius) + RGAS * (celsius + KELVIN) * lnk / 1000) / volume(reaction)


def gauge(celsius, ca=1.0, an=1.0):
    """The pressure of a rock with garnet, plagioclase, kyanite and quartz, in GPa."""
    return pressure(GASP, celsius, 3 * math.log(ca) - 3 * math.log(an))


def depth(gpa, density=2.9):
    """eq:gba-depth in km for a density in g/cm3."""
    return gpa * 1000 / (density * 9.81)


SWAP = 0.0232745                                             # GPa per K of the exchange between garnet and mica, see the notes
TRIPLE = (531.7, 0.413)
assert abs(pressure(KA, TRIPLE[0]) - pressure(KS, TRIPLE[0])) < 0.001 and round(pressure(KA, TRIPLE[0]), 3) == TRIPLE[1]
assert [round(gauge(t), 2) for t in (577, 650, 727)] == [1.14, 1.28, 1.43]
assert [round(gauge(t, 0.1, 0.3), 3) for t in (575, 650, 725)] == [0.782, 0.895, 1.009]
assert [round(pressure(DIAMOND, t), 2) for t in (25, 1227)] == [1.54, 4.36]
assert round(depth(gauge(650, 0.1, 0.3)), 1) == 31.5


class Fields(Plot):
    """The map of the three crystals of Al2SiO5 in a frame, °C against GPa. The lines come from the tables."""

    def __init__(self, c, frame, xs=(400, 800), ys=(0, 1)):
        super().__init__(c, frame, xs, ys)
        (t3, p3), (a, b), top = TRIPLE, xs, ys[1]
        up = [float(t) for t in np.linspace(t3, b, 24)]
        ka = [(float(t), pressure(KA, t)) for t in np.linspace(a, t3, 16)]
        ks = [(t, pressure(KS, t)) for t in up if pressure(KS, t) <= top]
        sa = [(t, pressure(AS, t)) for t in up if pressure(AS, t) >= 0]
        zero = sa[-1][0] + sa[-1][1] / 0.0019
        if zero < b:
            sa.append((zero, 0.0))
        self.field([*ka, (t3, p3), *ks, (b, top), (a, top)] if ks[-1][0] >= b - 1 else [*ka, (t3, p3), *ks, (ks[-1][0], top), (a, top)], tint(KY, 0.8))
        self.field([(a, 0), *ka, (t3, p3), *sa], tint(AND, 0.75))
        self.field([(t3, p3), *ks, (b, ks[-1][1]), (b, 0), *sa[::-1]], tint(SIL, 0.72))
        for pts in (ka, ks, sa):
            self.points([t for t, _ in pts], [p for _, p in pts])

    def sheet(self, xt=(400, 500, 600, 700, 800), yt=(0, 0.2, 0.4, 0.6, 0.8, 1.0)):
        self.axes(xt, yt, "temperature, °C", "pressure, GPa")

    def names(self, ky=(480, 0.72), an=(500, 0.14), si=(705, 0.38)):
        for (x, y), name, color in ((ky, "kyanite", KY), (an, "andalusite", AND), (si, "sillimanite", SIL)):
            bold(self.c, *self.at(x, y), name, color=color)


def table(c, x, y, widths, rows, step=0.66, head=True, colors=None, size=None):
    """Rows of words on a light ground. x is the left end, y the top; a width is the room of a column in centimetres."""
    long = sum(widths)
    for i, row in enumerate(rows):
        v = y - (i + 0.5) * step
        if head and i == 0:
            rect(c, x, v - step / 2, x + long, v + step / 2, color=None, fill=tint(GREY, 0.82), layer=BACK)
        c.segment((x, v - step / 2), (x + long, v - step / 2), color=PALE, width=0.7)
        u = x
        for j, cell in enumerate(row):
            kw = {"size": size} if size else {}
            color = colors[i][j] if colors and colors[i] and colors[i][j] else INK
            (bold if head and i == 0 else words)(c, u + 0.15, v, cell, pos="right", color=color, **kw)
            u += widths[j]


__all__ = ["AND", "AS", "BACK", "BAD", "CARBON", "DIAMOND", "FILL", "FINE", "Fields", "FULL", "GARNET", "GASP", "GREY", "INK", "KA", "KELVIN", "KS", "KY", "LABEL", "LEAF", "MARK", "MELT", "MICA", "PALE",
           "PLAG", "Plot", "QUARTZ", "RGAS", "SHELL", "SIL", "STRUT", "SWAP", "TRIPLE", "VOLUME", "W", "WATER", "ball", "blade", "blob", "bold", "card", "cross", "depth", "energy", "figure", "garnet",
           "gauge", "lines", "math", "np", "number", "page", "pressure", "rect", "ring", "rows", "stone", "table", "tint", "volume", "way", "words"]
