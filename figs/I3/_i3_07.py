"""Shared by the figures of I3, Chapter 7: Vaska's complex from its crystal, squares and octahedra with typical distances, a small graph, and
the numbers of data/I3/rhodium-rates.

    draw(c, (3, 3), built("Ir", ("H", UP), ("CO", LEFT)), 25, 18, 0.5, LETTERS)
    X, Y = graph(c, (1.5, 1.0, 9.0, 5.5), (0, 4), (0, 40), (0, 1, 2, 3, 4), (0, 10, 20, 30, 40))

Run the file to check it.
"""

import csv
import math
import os

import _i3_complex
from _i3 import EDGE, SHORE, say
from _i3_complex import Mol, add, laid, unit
from _i3_numbers import ROOT

from chb.figlib import tint

RATES = os.path.join(ROOT, "data", "I3", "rhodium-rates", "extract")
IODINE, OLD, NEW = "#9D174D", "#475569", "#1D4ED8"                      # iodine; what stood there before; what has come
_i3_complex.HUE["I"], _i3_complex.SIZE["I"] = IODINE, 0.56
LETTERS = ("P", "Cl", "I", "H")
UP, DOWN, LEFT, RIGHTWARD, FRONT, BACK = (0, 0, 1), (0, 0, -1), (0, -1, 0), (0, 1, 0), (1, 0, 0), (-1, 0, 0)
FAR = {"H": 1.62, "P": 2.32, "Cl": 2.36, "I": 2.7, "CO": 1.85, "CH3": 2.1, "O": 2.05}            # typical distances in angstroms
KB, H, R = 1.380649e-23, 6.62607015e-34, 8.314462618

# COD record 4123289, without the hydrogen atoms
VASKA = (
    [("Ir", (0.0, 0.0, 0.0)), ("P", (0.489, 1.176, -1.922)), ("Cl", (1.41, -1.723, -0.803)), ("P", (-0.493, -1.234, 1.924)), ("C", (2.249, 1.144,
     -2.377)), ("C", (-0.613, 1.493, -4.486)), ("C", (-0.431, 0.681, -3.385)), ("C", (-2.261, -1.102, 2.41)), ("C", (0.086, 3.003, -1.889)), ("C",
     (-0.971, -0.612, -3.382)), ("C", (0.453, -0.551, 3.363)), ("C", (0.626, -1.292, 4.548)), ("C", (1.035, 0.685, 3.28)), ("C", (-0.667, 5.671,
     -1.608)), ("C", (1.379, -0.757, 5.594)), ("C", (-0.195, -2.993, 1.88)), ("C", (3.204, 1.283, -1.372)), ("C", (1.091, -3.503, 1.915)), ("C",
     (-2.663, -1.108, 3.745)), ("C", (-3.206, -1.011, 1.386)), ("C", (-1.844, -0.226, -5.604)), ("C", (1.791, 1.212, 4.303)), ("C", (1.066, 3.994,
     -1.794)), ("C", (-4.013, -1.096, 4.067)), ("C", (-1.298, 1.027, -5.595)), ("C", (-1.257, -3.889, 1.751)), ("C", (1.96, 0.502, 5.468)), ("C",
     (-4.949, -1.139, 3.058)), ("C", (-1.682, -1.058, -4.501)), ("C", (-1.643, 4.683, -1.691)), ("C", (4.552, 1.235, -1.651)), ("C", (0.667, 5.332,
     -1.612)), ("C", (-4.562, -0.993, 1.705)), ("C", (-1.079, 1.255, 0.566)), ("O", (-1.756, 2.059, 0.961)), ("C", (2.686, 1.024, -3.698)), ("C",
     (4.984, 0.978, -2.941)), ("C", (-1.256, 3.366, -1.826)), ("C", (4.055, 0.935, -3.965)), ("C", (-1.005, -5.255, 1.704)), ("C", (0.266, -5.746,
     1.732)), ("C", (1.332, -4.866, 1.829))], [(0, 1), (0, 2), (0, 3), (0, 33), (1, 4), (1, 6), (1, 8), (3, 7), (3, 10), (3, 15), (4, 16), (4, 35),
     (5, 6), (5, 24), (6, 9), (7, 18), (7, 19), (8, 22), (8, 37), (9, 28), (10, 11), (10, 12), (11, 14), (12, 21), (13, 29), (13, 31), (14, 26), (15,
     17), (15, 25), (16, 30), (17, 41), (18, 23), (19, 32), (20, 24), (20, 28), (21, 26), (22, 31), (23, 27), (25, 39), (27, 32), (29, 37), (30, 36),
     (33, 34), (35, 38), (36, 38), (39, 40), (40, 41)],
)


def flat():
    """Vaska's complex with its square in the plane of x and y: chlorine to the right, the phosphorus atoms to the front and to the back."""
    kinds = {VASKA[0][k][0] + str(k): VASKA[0][k][1] for k in range(1, len(VASKA[0])) if (0, k) in VASKA[1]}
    cl = next(p for k, p in kinds.items() if k.startswith("Cl"))
    q = next(p for k, p in kinds.items() if k.startswith("P"))
    up = (q[1] * cl[2] - q[2] * cl[1], q[2] * cl[0] - q[0] * cl[2], q[0] * cl[1] - q[1] * cl[0])
    return laid(VASKA, (0, 0, 0), cl, up)


def methyl(m, metal, way, far=2.1, short=False):
    """A methyl group: carbon, and three hydrogen atoms that point away from the metal."""
    p, w = m.atoms[metal][1], unit(way)
    q = add(p, w, far)
    m.atom("C", q, metal)
    c = len(m.atoms) - 1
    if short:
        return m
    u = unit((w[1], -w[0], 0) if abs(w[2]) < 0.9 else (1, 0, 0))
    v = (w[1] * u[2] - w[2] * u[1], w[2] * u[0] - w[0] * u[2], w[0] * u[1] - w[1] * u[0])
    for k in range(3):
        a = 2 * math.pi * k / 3 + 0.5
        m.atom("h", add(add(add(q, w, 0.36), u, 1.03 * math.cos(a)), v, 1.03 * math.sin(a)), c)
    return m


_i3_complex.HUE["h"], _i3_complex.SIZE["h"] = _i3_complex.HUE["H"], 0.2     # a hydrogen atom on carbon, without a sign


def built(metal, *near):
    """A metal with neighbours (kind, way) at typical distances."""
    m = Mol().atom(metal, (0, 0, 0))
    for kind, way in near:
        if kind == "CO":
            m.carbonyl(0, way, FAR["CO"])
        elif kind == "CH3":
            methyl(m, 0, way)
        else:
            m.atom(kind, add((0, 0, 0), unit(way), FAR[kind]), 0)
    return m


def slant(a):
    """A way in the plane of y and z, a degrees up from the right."""
    return (0, math.cos(math.radians(a)), math.sin(math.radians(a)))


def graph(c, box, xs, ys, xt, yt, xl="", yl="", fx="{:g}", fy="{:g}", net=True):
    """A small graph in the field box of the page. Gives the two scales."""
    x0, y0, x1, y1 = box
    X = lambda v: x0 + (v - xs[0]) / (xs[1] - xs[0]) * (x1 - x0)
    Y = lambda v: y0 + (v - ys[0]) / (ys[1] - ys[0]) * (y1 - y0)
    for v in yt:
        if net:
            c.segment((x0, Y(v)), (x1, Y(v)), color="light", width=0.7)
        say(c, x0 - 0.14, Y(v), "$" + fy.format(v) + "$", pos="left")
    for v in xt:
        c.segment((X(v), y0), (X(v), y0 - 0.09), color="ink", width=0.8)
        say(c, X(v), y0 - 0.34, "$" + fx.format(v) + "$")
    c.segment((x0, y0), (x1, y0), color="ink", width=0.9)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.9)
    if xl:
        say(c, (x0 + x1) / 2, y0 - 0.86, xl)
    if yl:
        say(c, x0 - 0.1, y1 + 0.38, yl, pos="right")
    return X, Y


def rows(c, x, y, widths, cells, h=0.62, head=True, tones=None, aligns=None):
    """A table with its upper left corner at (x, y). cells are rows of words; "" is empty and "_" is a line to write on. Gives the lower edge."""
    whole = sum(widths)
    for r, line in enumerate(cells):
        top = y - r * h
        fill = tint(EDGE, 0.86) if head and r == 0 else (tones or {}).get(r)
        if fill:
            c.polygon([(x, top), (x + whole, top), (x + whole, top - h), (x, top - h)], fill=fill, color=None, width=0)
        at = x
        for k, (w, word) in enumerate(zip(widths, line, strict=True)):
            if word == "_":
                c.segment((at + 0.25, top - 0.72 * h), (at + w - 0.25, top - 0.72 * h), color=SHORE, width=0.9)
            elif word:
                left = (aligns or "l" + "c" * len(widths))[k] == "l"
                say(c, at + (0.15 if left else w / 2), top - h / 2, word, pos="right" if left else "center")
            at += w
        c.segment((x, top - h), (x + whole, top - h), color=SHORE, width=0.7)
    c.segment((x, y), (x + whole, y), color=SHORE, width=0.7)
    return y - len(cells) * h


def rate(dh, ds, t):
    """The constant from the barrier: kJ/mol, J/(mol K), kelvin."""
    return KB * t / H * math.exp(ds / R) * math.exp(-dh * 1e3 / (R * t))


def data(name):
    with open(os.path.join(RATES, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    pm = [round(100 * math.dist(VASKA[0][0][1], VASKA[0][k][1]), 1) for k in range(1, len(VASKA[0])) if (0, k) in VASKA[1]]
    assert all(abs(p - q) < 0.15 for p, q in zip(sorted(pm), (174.9, 230.5, 233.8, 236.7), strict=True)), pm
    a, b = rate(50, -165, 298.15), rate(41, -166, 298.15)
    assert abs(a / 2.60e-5 - 1) < 0.01 and abs(b / 8.70e-4 - 1) < 0.01 and round(b / a, 1) == 33.5
    assert len(built("Ir", ("H", UP), ("CH3", LEFT), ("CO", DOWN)).atoms) == 8
    print("the numbers of Chapter 7: checked")


if __name__ == "__main__":
    check()
