"""I2, Chapter 12, Section 5: fig:exg-one-out, fig:exg-one-in, fig:exg-newcomer, fig:exg-check-way."""

import math

from _i2 import STRUT, page
from _i2_10 import Frame
from _i2_12_draw import AMMONIA, EDGE, IN, NEW, OUT, dot, flat, panel, seat, square_card

from chb.figlib import FULL, figure

GREY = "#64748B"


def way(tops, middle):
    """The energy on the way: 0 at both ends, two passes and a valley between them. Made of cosines, so that it is smooth."""
    stops = [(0.0, 0.0), (0.14, 0.0), (0.34, tops[0]), (0.5, middle), (0.66, tops[1]), (0.86, 0.0), (1.0, 0.0)]
    out = []
    for (a, u), (b, v) in zip(stops, stops[1:]):
        for k in range(20):
            s = k / 20
            out.append((a + (b - a) * s, u + (v - u) * (1 - math.cos(math.pi * s)) / 2))
    return out + [(1.0, 0.0)]


def seats(c, x, y, r, taken, new=None, empty=(), off=()):
    """A flat metal with places for old ligands (round) and for the newcomer (a square). off gives ligands in the water: (x, y, kind)."""
    n = len(taken)
    pts = [seat(x, y, r, k, n) for k in range(n)]
    for k, (p, kind) in enumerate(zip(pts, taken)):
        if kind:
            c.segment(seat(x, y, 0.36 * r, k, n), seat(x, y, 0.8 * r, k, n), color="ink", width=1.0)
    c.circle((x, y), 0.36 * r, fill="#CBD5E1", color=EDGE, width=1.0)
    c.label((x, y), r"\mathrm{M}", pos="center", gap=0, size="footnotesize", tick=True)
    for p, kind in zip(pts, taken):
        if kind == "old":
            dot(c, p, AMMONIA, 0.2 * r)
        elif kind == "new":
            square_card(c, p, NEW, s=0.19 * r, fill=NEW)
        else:
            c.circle(p, 0.2 * r, fill="white", color="#94A3B8", width=0.9, dash="dotted")
    for u, v, kind in off:
        if kind == "old":
            dot(c, (x + u, y + v), AMMONIA, 0.2 * r)
        else:
            square_card(c, (x + u, y + v), NEW, s=0.19 * r, fill=NEW)


SIX = ["old"] * 6
AFTER = ["old", "new", "old", "old", "old", "old"]


def row(c, middle, off, curve, colour, words):
    y = 5.75
    xs = (2.0, 6.73, 11.4)
    seats(c, xs[0], y, 1.0, SIX, off=((1.75, -0.6, "new"),))
    seats(c, xs[1], y, 1.0, middle, off=off)
    seats(c, xs[2], y, 1.0, AFTER, off=((1.6, 0.95, "old"),))
    for a, b in ((4.25, 4.95), (8.75, 9.45)):
        c.arrow((a, y), (b, y), color="ink", width=1.5)
    f = Frame(c, 0.9, 0.75, 12.9, 3.6, (0, 1), (-0.12, 1.12))
    c.path([f.at(u, v) for u, v in curve], color=colour, width=2.1)
    for u, word, dy in ((0.07, "six", -0.02), (0.5, words, 0), (0.93, "six", -0.02)):
        level = curve[60][1] if u == 0.5 else 0.0
        c.text((f.x(u), f.y(level) - 0.32), STRUT + word, gap=0, color=colour)
    c.arrow((0.6, 0.75), (0.6, 3.6), color="ink", width=1.1)
    c.text((0.45, 4.0), STRUT + "energy", pos="right", gap=0)


@figure("i2-12-one-out-first", size=(FULL, 2.8), aspect="auto", kind="energy-profile",
        alt="Three flat drawings: a metal with six round ligands and a square newcomer in the water, the metal with five and one empty place, with both the "
            "old ligand and the newcomer in the water, and the metal with five round ligands and the square one. Below, the energy: a high pass, a "
            "small valley for the five, a lower pass.")
def one_out(c):
    page(c, FULL, 2.8)
    row(c, ["old", None, "old", "old", "old", "old"], ((1.75, -0.6, "new"), (1.6, 0.95, "old")), way((1.0, 0.86), 0.72), OUT, "five")


@figure("i2-12-one-in-first", size=(FULL, 2.8), aspect="auto", kind="energy-profile",
        alt="Three flat drawings: a metal with six round ligands and a square newcomer in the water, the metal with seven neighbours, one of them square, and "
            "the metal with five round ligands and the square one, with an old ligand in the water. Below, the energy: a high pass, a small valley for "
            "the seven, a lower pass.")
def one_in(c):
    page(c, FULL, 2.8)
    row(c, ["old", "old", "new", "old", "old", "old", "old"], (), way((1.0, 0.86), 0.72), IN, "seven")


@figure("i2-12-does-the-newcomer-count", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two graphs of the rate against the concentration of the newcomer. Left, one out first: one flat line for Y and Z. Right, one in first: two "
            "lines through zero, the one for Y three times as steep as the one for Z.")
def newcomer(c):
    page(c, FULL, 2.5)
    for x0, title, colour in ((0.9, "one out first", OUT), (7.6, "one in first", IN)):
        f = Frame(c, x0, 1.2, x0 + 4.9, 5.2, (0, 1.05), (0, 1.1))
        f.axes((), (), "newcomer in the water", "")
        c.text((x0 + 0.1, 5.75), STRUT + rf"\textbf{{{title}}}", pos="right", gap=0, color=colour)
        if colour == OUT:
            c.segment(f.at(0, 0.6), f.at(1, 0.6), color=colour, width=2.0)
            c.text((f.x(0.95), f.y(0.6) + 0.3), STRUT + "Y and Z", pos="left", gap=0, color=colour)
        else:
            for word, slope, dash in (("Y", 0.96, "solid"), ("Z", 0.32, "dashed")):
                c.segment(f.at(0, 0), f.at(1, slope), color=colour, width=2.0, dash=dash)
                c.text((f.x(1) + 0.15, f.y(slope)), STRUT + word, pos="right", gap=0, color=colour)
        c.text((x0 + 4.9, 5.75), STRUT + "rate upwards", pos="left", gap=0, color="mutedtext")


@figure("i2-12-check-which-way", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="A graph of the rate against the concentration of the newcomer with three straight lines. P is flat. Q starts at zero and climbs. R starts "
            "above zero and climbs.")
def check(c):
    page(c, FULL, 2.45)
    f = Frame(c, 3.0, 1.15, 10.6, 5.5, (0, 0.42), (0, 4.8))
    f.axes((0, 0.1, 0.2, 0.3, 0.4), (0, 1, 2, 3, 4), "newcomer in mol/L", "rate, some unit")
    for word, a, b, colour, dash in (("P", 3.4, 0.0, "#0F6868", "solid"), ("Q", 0.0, 11.0, "#7C3AED", "dashed"), ("R", 1.0, 3.0, "#B45309", "solid")):
        c.segment(f.at(0, a), f.at(0.4, a + 0.4 * b), color=colour, width=2.0, dash=dash)
        c.text((f.x(0.4) + 0.2, f.y(a + 0.4 * b)), STRUT + rf"\textbf{{{word}}}", pos="right", gap=0, color=colour)
